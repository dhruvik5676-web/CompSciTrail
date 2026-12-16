
from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('<slug:slug>/', views.course_detail, name='course_detail'),
    path('<slug:slug>/review/add/', views.add_course_review, name='add_course_review'),

path('<slug:slug>/review/edit/', views.edit_course_review, name='edit_course_review'),

path('<slug:slug>/review/delete/', views.delete_course_review, name='delete_course_review'),
]
