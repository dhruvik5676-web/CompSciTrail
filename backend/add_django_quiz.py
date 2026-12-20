
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

course = Course.objects.get(id=9)

quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="Django Framework – Basic Assessment",
    defaults={
        "description": "Test your knowledge of Django fundamentals, project structure, apps, URLs, views, templates, models, ORM, migrations, forms, admin and authentication.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    (
        "What is Django?",
        "A JavaScript library",
        "A Python web framework",
        "A database",
        "An operating system",
        "B"
    ),
    (
        "Which programming language is used with Django?",
        "Java",
        "C++",
        "Python",
        "JavaScript",
        "C"
    ),
    (
        "Which command creates a new Django project?",
        "django startproject",
        "python manage.py startproject",
        "django-admin startproject",
        "python create project",
        "C"
    ),
    (
        "Which command creates a new Django application?",
        "python manage.py startapp",
        "python manage.py createapp",
        "django-admin createapp",
        "django startapp",
        "A"
    ),
    (
        "Which file contains the main Django project settings?",
        "views.py",
        "models.py",
        "settings.py",
        "admin.py",
        "C"
    ),
    (
        "Which file is commonly used to define URL patterns?",
        "urls.py",
        "forms.py",
        "apps.py",
        "tests.py",
        "A"
    ),
    (
        "Which file contains database model definitions?",
        "views.py",
        "models.py",
        "urls.py",
        "admin.py",
        "B"
    ),
    (
        "Which command applies database migrations?",
        "python manage.py makemigrations",
        "python manage.py migrate",
        "python manage.py runserver",
        "python manage.py createsuperuser",
        "B"
    ),
    (
        "Which command creates migration files?",
        "python manage.py migrate",
        "python manage.py makemigrations",
        "python manage.py check",
        "python manage.py shell",
        "B"
    ),
    (
        "Which function is commonly used to render a template in a view?",
        "redirect()",
        "render()",
        "reverse()",
        "include()",
        "B"
    ),
    (
        "Which file is commonly used to register models in Django Admin?",
        "admin.py",
        "settings.py",
        "urls.py",
        "apps.py",
        "A"
    ),
    (
        "What does ORM stand for?",
        "Object Relational Mapping",
        "Online Request Manager",
        "Object Response Method",
        "Open Resource Model",
        "A"
    ),
    (
        "Which Django field is commonly used for short text?",
        "TextField",
        "CharField",
        "IntegerField",
        "BooleanField",
        "B"
    ),
    (
        "Which field creates a many-to-one relationship?",
        "ManyToManyField",
        "OneToOneField",
        "ForeignKey",
        "TextField",
        "C"
    ),
    (
        "Which Django template syntax displays a variable?",
        "{% variable %}",
        "{{ variable }}",
        "[[ variable ]]",
        "<variable>",
        "B"
    ),
    (
        "Which template tag is used to extend a base template?",
        "{% include %}",
        "{% block %}",
        "{% extends %}",
        "{% load %}",
        "C"
    ),
    (
        "Which decorator requires a user to be logged in?",
        "@admin_required",
        "@login_required",
        "@authenticated",
        "@user_login",
        "B"
    ),
    (
        "Which command creates an administrator account?",
        "python manage.py createadmin",
        "python manage.py admin",
        "python manage.py createsuperuser",
        "python manage.py superuser",
        "C"
    ),
    (
        "Which file commonly contains Django application views?",
        "models.py",
        "views.py",
        "admin.py",
        "apps.py",
        "B"
    ),
    (
        "Which command starts the Django development server?",
        "python manage.py runserver",
        "python manage.py startserver",
        "django run",
        "python start.py",
        "A"
    ),
]

for question_text, a, b, c, d, answer in questions:
    Question.objects.update_or_create(
        quiz=quiz,
        question_text=question_text,
        defaults={
            "option_a": a,
            "option_b": b,
            "option_c": c,
            "option_d": d,
            "correct_answer": answer,
        }
    )

print("Django quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", quiz.questions.count())
print("Published:", quiz.is_published)
