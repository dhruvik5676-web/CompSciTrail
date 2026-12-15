
from django.shortcuts import render, get_object_or_404
from .models import Course


def course_list(request):
    courses = Course.objects.filter(
        is_published=True
    ).select_related('category', 'instructor')

    return render(
        request,
        'curriculum/course_list.html',
        {'courses': courses}
    )


def course_detail(request, slug):
    course = get_object_or_404(
        Course.objects.select_related('category', 'instructor'),
        slug=slug,
        is_published=True
    )

    lessons = course.lessons.filter(is_published=True)

    return render(
        request,
        'curriculum/course_detail.html',
        {
            'course': course,
            'lessons': lessons
        }
    )
