

from django.urls import path
from apps.accounts import api_views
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
path('wishlist/', views.wishlist, name='wishlist'),

path('wishlist/add/<int:course_id>/', views.add_to_wishlist, name='add_to_wishlist'),

path('wishlist/remove/<int:course_id>/', views.remove_from_wishlist, name='remove_from_wishlist'),
path(
    'api/register/',
    api_views.StudentRegistrationAPIView.as_view(),
    name='api_student_register'
),
path(
    'api/login/',
    api_views.StudentLoginAPIView.as_view(),
    name='api_student_login'
),
path(
    'api/profile/',
    api_views.StudentProfileAPIView.as_view(),
    name='api_student_profile'
),

path(
    'api/logout/',
    api_views.StudentLogoutAPIView.as_view(),
    name='api_student_logout'
),
path(
    'api/my-courses/',
    api_views.StudentEnrolledCoursesAPIView.as_view(),
    name='api_my_courses'
),

]

