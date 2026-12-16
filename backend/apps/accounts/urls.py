

from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path(
        'enroll/<slug:course_slug>/',
        views.enroll_course,
        name='enroll_course'
    ),

    path('profile/', views.profile, name='profile'),
    path('my-courses/', views.my_courses, name='my_courses'),

    path(
    'learning/<slug:course_slug>/',
    views.course_learning,
    name='course_learning'
),

path(
    'learning/<slug:course_slug>/lesson/<int:lesson_id>/',
    views.lesson_detail,
    name='lesson_detail'
),
path(
    'learning/<slug:course_slug>/lesson/<int:lesson_id>/complete/',
    views.mark_lesson_completed,
    name='mark_lesson_completed'
),

]

