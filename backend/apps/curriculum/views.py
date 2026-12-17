

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import models
from django.core.paginator import Paginator
from .models import Course, Category, CourseReview
from apps.accounts.models import Enrollment






def course_list(request):

    courses = Course.objects.filter(
        is_published=True
    ).select_related('category', 'instructor')

    # Search Courses
    search_query = request.GET.get('search', '')

    if search_query:
        courses = courses.filter(
            title__icontains=search_query
        )

    # Category Filter
    category_id = request.GET.get('category', '')

    if category_id:
        courses = courses.filter(
            category_id=category_id
        )

    # Level Filter
    level = request.GET.get('level', '')

    if level:
        courses = courses.filter(level=level)

    # Price Filter
    price = request.GET.get('price', '')

    if price == 'free':
        courses = courses.filter(price=0)

    elif price == 'paid':
        courses = courses.filter(price__gt=0)

    # Course Sorting
    sort_by = request.GET.get('sort', 'newest')

    if sort_by == 'oldest':
        courses = courses.order_by('created_at')

    elif sort_by == 'price_low':
        courses = courses.order_by('price', '-created_at')

    elif sort_by == 'price_high':
        courses = courses.order_by('-price', '-created_at')

    elif sort_by == 'name':
        courses = courses.order_by('title')

    else:
        sort_by = 'newest'
        courses = courses.order_by('-created_at')

    # Get Categories
    categories = Category.objects.all()

    # Course Pagination
    paginator = Paginator(courses, 6)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    # Preserve Search and Filter Parameters
    query_params = request.GET.copy()
    query_params.pop('page', None)

    # Context
    context = {
        'courses': page_obj,
        'page_obj': page_obj,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
        'selected_level': level,
        'selected_price': price,
        'selected_sort': sort_by,
        'query_params': query_params.urlencode(),
    }

    return render(
        request,
        'curriculum/course_list.html',
        context
    )


def course_detail(request, slug):
    course = get_object_or_404(
        Course,
        slug=slug,
        is_published=True
    )

    lessons = course.lessons.filter(
        is_published=True
    ).order_by('order')

    reviews = CourseReview.objects.filter(
        course=course
    ).select_related('student')

    average_rating = reviews.aggregate(
        average=models.Avg('rating')
    )['average'] or 0

    user_review = None
    is_enrolled = False

    if request.user.is_authenticated:
        is_enrolled = Enrollment.objects.filter(
            student=request.user,
            course=course,
            is_active=True
        ).exists()

        user_review = reviews.filter(
            student=request.user
        ).first()

    context = {
        'course': course,
        'lessons': lessons,
        'reviews': reviews,
        'average_rating': round(average_rating, 1),
        'total_reviews': reviews.count(),
        'user_review': user_review,
        'is_enrolled': is_enrolled,
    }

    return render(
        request,
        'curriculum/course_detail.html',
        context
    )


@login_required
def add_course_review(request, slug):

    if request.method != 'POST':
        return redirect('course_detail', slug=slug)

    course = get_object_or_404(
        Course,
        slug=slug,
        is_published=True
    )

    enrollment = Enrollment.objects.filter(
        student=request.user,
        course=course,
        is_active=True
    ).exists()

    if not enrollment:
        messages.error(request, 'You must enroll in this course before reviewing it.')
        return redirect('course_detail', slug=slug)

    rating = request.POST.get('rating')
    review_text = request.POST.get('review', '').strip()

    if not rating or not rating.isdigit() or int(rating) not in range(1, 6):
        messages.error(request, 'Please select a valid rating.')
        return redirect('course_detail', slug=slug)

    if not review_text:
        messages.error(request, 'Please write your review.')
        return redirect('course_detail', slug=slug)

    review, created = CourseReview.objects.update_or_create(
        student=request.user,
        course=course,
        defaults={
            'rating': int(rating),
            'review': review_text
        }
    )

    if created:
        messages.success(request, 'Your review has been added successfully!')
    else:
        messages.success(request, 'Your review has been updated successfully!')

    return redirect('course_detail', slug=slug)


@login_required
def edit_course_review(request, slug):

    course = get_object_or_404(Course, slug=slug)

    review = get_object_or_404(
        CourseReview,
        student=request.user,
        course=course
    )

    if request.method == 'POST':
        rating = request.POST.get('rating')
        review_text = request.POST.get('review', '').strip()

        if not rating or not rating.isdigit() or int(rating) not in range(1, 6):
            messages.error(request, 'Please select a valid rating.')
        elif not review_text:
            messages.error(request, 'Please write your review.')
        else:
            review.rating = int(rating)
            review.review = review_text
            review.save()

            messages.success(request, 'Your review has been updated successfully!')
            return redirect('course_detail', slug=slug)

    return redirect('course_detail', slug=slug)


@login_required
def delete_course_review(request, slug):

    if request.method != 'POST':
        return redirect('course_detail', slug=slug)

    course = get_object_or_404(Course, slug=slug)

    review = get_object_or_404(
        CourseReview,
        student=request.user,
        course=course
    )

    review.delete()

    messages.success(request, 'Your review has been deleted successfully!')

    return redirect('course_detail', slug=slug)

