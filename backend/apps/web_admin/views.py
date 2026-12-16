
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from apps.curriculum.models import Category, Course, Lesson
from apps.accounts.models import Enrollment, LessonProgress

from .forms import CategoryForm


# =====================================
# ADMIN DASHBOARD
# =====================================

@staff_member_required
def admin_dashboard(request):

    total_students = User.objects.filter(
        is_staff=False,
        is_superuser=False
    ).count()

    total_courses = Course.objects.count()

    total_lessons = Lesson.objects.count()

    total_categories = Category.objects.count()

    total_enrollments = Enrollment.objects.count()

    total_completed_lessons = LessonProgress.objects.filter(
        is_completed=True
    ).count()

    recent_students = User.objects.filter(
        is_staff=False,
        is_superuser=False
    ).order_by('-date_joined')[:5]

    context = {
        'total_students': total_students,
        'total_courses': total_courses,
        'total_lessons': total_lessons,
        'total_categories': total_categories,
        'total_enrollments': total_enrollments,
        'total_completed_lessons': total_completed_lessons,
        'recent_students': recent_students,
    }

    return render(
        request,
        'web_admin/dashboard.html',
        context
    )


# =====================================
# CATEGORY LIST
# =====================================

@staff_member_required
def category_list(request):

    categories = Category.objects.all().order_by('-created_at')

    return render(
        request,
        'web_admin/categories.html',
        {'categories': categories}
    )


# =====================================
# ADD CATEGORY
# =====================================

@staff_member_required
def category_create(request):

    if request.method == 'POST':

        form = CategoryForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Category created successfully!'
            )

            return redirect('category_list')

    else:
        form = CategoryForm()

    return render(
        request,
        'web_admin/category_form.html',
        {
            'form': form,
            'title': 'Add Category'
        }
    )


# =====================================
# EDIT CATEGORY
# =====================================

@staff_member_required
def category_update(request, category_id):

    category = get_object_or_404(
        Category,
        id=category_id
    )

    if request.method == 'POST':

        form = CategoryForm(
            request.POST,
            instance=category
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Category updated successfully!'
            )

            return redirect('category_list')

    else:
        form = CategoryForm(instance=category)

    return render(
        request,
        'web_admin/category_form.html',
        {
            'form': form,
            'title': 'Edit Category'
        }
    )


# =====================================
# DELETE CATEGORY
# =====================================

@staff_member_required
def category_delete(request, category_id):

    category = get_object_or_404(
        Category,
        id=category_id
    )

    if request.method == 'POST':

        category.delete()

        messages.success(
            request,
            'Category deleted successfully!'
        )

        return redirect('category_list')

    return render(
        request,
        'web_admin/category_confirm_delete.html',
        {'category': category}
    )
