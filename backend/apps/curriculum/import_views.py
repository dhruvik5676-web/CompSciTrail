
import json
import secrets

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core import serializers
from django.db import transaction
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from apps.curriculum.models import Category, Tag, Course, Lesson


@csrf_exempt
@require_POST
def import_courses(request):

    # 1. Check import token
    expected_token = getattr(settings, "COURSE_IMPORT_TOKEN", None)
    received_token = request.headers.get("X-Course-Import-Token", "")

    if not expected_token or not received_token:
        return JsonResponse(
            {"error": "Import authentication failed."},
            status=403
        )

    if not secrets.compare_digest(str(expected_token), received_token):
        return JsonResponse(
            {"error": "Invalid import token."},
            status=403
        )

    # 2. Limit upload size to 5 MB
    if len(request.body) > 5 * 1024 * 1024:
        return JsonResponse(
            {"error": "File is too large."},
            status=413
        )

    # 3. Read JSON backup
    try:
        records = json.loads(request.body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return JsonResponse(
            {"error": "Invalid JSON file."},
            status=400
        )

    if not isinstance(records, list):
        return JsonResponse(
            {"error": "Expected a JSON list."},
            status=400
        )

    allowed_models = {
        "curriculum.category",
        "curriculum.tag",
        "curriculum.course",
        "curriculum.lesson",
    }

    # 4. Validate records
    for record in records:
        if not isinstance(record, dict):
            return JsonResponse(
                {"error": "Invalid record format."},
                status=400
            )

        if record.get("model") not in allowed_models:
            return JsonResponse(
                {"error": "Backup contains an unsupported model."},
                status=400
            )

    # 5. Find the live instructor account
    User = get_user_model()
    username_field = User.USERNAME_FIELD

    instructor = User.objects.filter(
        **{username_field: "dhruvik"}
    ).first()

    if instructor is None:
        return JsonResponse(
            {"error": "Live instructor account dhruvik was not found."},
            status=400
        )

    # 6. Prevent duplicate imports
    if (
        Category.objects.exists()
        or Tag.objects.exists()
        or Course.objects.exists()
        or Lesson.objects.exists()
    ):
        return JsonResponse(
            {"error": "Curriculum data already exists. Import cancelled."},
            status=409
        )

    # 7. Replace the old instructor ID with the live account ID
    for record in records:
        if record["model"] == "curriculum.course":
            record["fields"]["instructor"] = instructor.pk

    # 8. Import everything inside one database transaction
    try:
        with transaction.atomic():

            imported_objects = list(
                serializers.deserialize(
                    "json",
                    json.dumps(records),
                    ignorenonexistent=False
                )
            )

            for obj in imported_objects:
                obj.save()

            for obj in imported_objects:
                obj.save_m2m()

        return JsonResponse({
            "success": True,
            "message": "Courses and lessons imported successfully.",
            "records_imported": len(imported_objects)
        })

    except Exception:
        return JsonResponse(
            {"error": "Import failed. The database changes were rolled back."},
            status=400
        )
