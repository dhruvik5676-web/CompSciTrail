
from rest_framework import generics
from apps.curriculum.models import Course
from apps.curriculum.serializers import CourseSerializer
from apps.curriculum.models import Lesson
from apps.curriculum.serializers import LessonSerializer


class CourseListAPIView(generics.ListAPIView):

    serializer_class = CourseSerializer

    def get_queryset(self):
        return Course.objects.filter(
            is_published=True
        ).select_related('category', 'instructor')

class LessonListAPIView(generics.ListAPIView):

    serializer_class = LessonSerializer

    def get_queryset(self):
        return Lesson.objects.filter(
            is_published=True
        ).select_related('course')
