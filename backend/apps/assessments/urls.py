

from django.urls import path
from . import views

urlpatterns = [
    path('', views.quiz_list, name='quiz_list'),
    path('history/', views.quiz_history, name='quiz_history'),
    path('<int:quiz_id>/start/', views.start_quiz, name='start_quiz'),
    path('result/<int:attempt_id>/', views.quiz_result, name='quiz_result'),
    path('performance/', views.performance_report, name='performance_report'),
]
