
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Enrollment, LessonProgress
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from apps.curriculum.models import Course
from .forms import UserUpdateForm, ProfileUpdateForm
from .models import UserProfile
from apps.curriculum.models import Lesson
from django.utils import timezone



def register(request):
    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)
        return redirect('dashboard')

    return render(request, 'accounts/register.html')


def user_login(request):
    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'accounts/login.html')


def user_logout(request):
    if request.method == 'POST':
        logout(request)

    return redirect('login')


@login_required
def dashboard(request):

    student = request.user

    enrollments = Enrollment.objects.filter(
        student=student,
        is_active=True
    ).select_related('course')

    total_courses = enrollments.count()

    completed_lessons = LessonProgress.objects.filter(
        student=student,
        is_completed=True
    ).count()

    # Calculate progress for each course
    for enrollment in enrollments:

        total_lessons = enrollment.course.lessons.filter(
            is_published=True
        ).count()

        completed = LessonProgress.objects.filter(
            student=student,
            lesson__course=enrollment.course,
            lesson__is_published=True,
            is_completed=True
        ).count()

        if total_lessons > 0:
            enrollment.progress = round(
                (completed / total_lessons) * 100
            )
        else:
            enrollment.progress = 0

    context = {
        'student': student,
        'total_courses': total_courses,
        'completed_lessons': completed_lessons,
        'enrollments': enrollments,
    }

    return render(request, 'accounts/dashboard.html', context)

@login_required
def enroll_course(request, course_slug):

    if request.method != 'POST':
        return redirect('course_detail', slug=course_slug)

    course = get_object_or_404(
        Course,
        slug=course_slug,
        is_published=True
    )

    enrollment, created = Enrollment.objects.get_or_create(
        student=request.user,
        course=course,
        defaults={'is_active': True}
    )

    if created:
        messages.success(
            request,
            'Successfully enrolled in this course!'
        )

    elif not enrollment.is_active:
        enrollment.is_active = True
        enrollment.save(update_fields=['is_active'])

        messages.success(
            request,
            'Your course enrollment has been reactivated!'
        )

    else:
        messages.info(
            request,
            'You are already enrolled in this course.'
        )

    return redirect('course_detail', slug=course.slug)
@login_required
def profile(request):

    # Get or create student profile
    user_profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        user_form = UserUpdateForm(
            request.POST,
            instance=request.user
        )

        profile_form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=user_profile
        )

        if user_form.is_valid() and profile_form.is_valid():

            user_form.save()
            profile_form.save()

            messages.success(
                request,
                'Your profile has been updated successfully!'
            )

            return redirect('profile')

    else:

        user_form = UserUpdateForm(instance=request.user)

        profile_form = ProfileUpdateForm(instance=user_profile)

    context = {
        'user_form': user_form,
        'profile_form': profile_form,
        'user_profile': user_profile,
    }

    return render(request, 'accounts/profile.html', context)
@login_required
def my_courses(request):

    enrollments = Enrollment.objects.filter(
        student=request.user,
        is_active=True
    ).select_related('course', 'course__category')

    context = {
        'enrollments': enrollments,
    }

    return render(
        request,
        'accounts/my_courses.html',
        context
    )
@login_required
def course_learning(request, course_slug):
    enrollment = get_object_or_404(
        Enrollment,
        student=request.user,
        course__slug=course_slug,
        is_active=True
    )

    course = enrollment.course

    lessons = course.lessons.filter(
        is_published=True
    ).order_by('order')

    return render(
        request,
        'accounts/course_learning.html',
        {
            'course': course,
            'lessons': lessons,
            'enrollment': enrollment,
        }
    )
@login_required
def lesson_detail(request, course_slug, lesson_id):

    enrollment = get_object_or_404(
        Enrollment,
        student=request.user,
        course__slug=course_slug,
        is_active=True
    )

    course = enrollment.course

    lesson = get_object_or_404(
        Lesson,
        id=lesson_id,
        course=course,
        is_published=True
    )

    lessons = course.lessons.filter(
        is_published=True
    ).order_by('order')

    progress = LessonProgress.objects.filter(
        student=request.user,
        lesson=lesson,
        is_completed=True
    ).first()

    context = {
        'course': course,
        'lesson': lesson,
        'lessons': lessons,
        'is_completed': progress is not None,
    }

    return render(
        request,
        'accounts/lesson_detail.html',
        context
    )
@login_required
def mark_lesson_completed(request, course_slug, lesson_id):

    if request.method != 'POST':
        return redirect(
            'lesson_detail',
            course_slug=course_slug,
            lesson_id=lesson_id
        )

    enrollment = get_object_or_404(
        Enrollment,
        student=request.user,
        course__slug=course_slug,
        is_active=True
    )

    lesson = get_object_or_404(
        Lesson,
        id=lesson_id,
        course=enrollment.course,
        is_published=True
    )

    progress, created = LessonProgress.objects.get_or_create(
        student=request.user,
        lesson=lesson
    )

    progress.is_completed = True
    progress.completed_at = timezone.now()
    progress.save()

    messages.success(
        request,
        'Lesson marked as completed successfully!'
    )

    return redirect(
        'lesson_detail',
        course_slug=course_slug,
        lesson_id=lesson_id
    )