
from rest_framework import serializers
from apps.curriculum.models import Course
from apps.curriculum.models import Lesson


class CourseSerializer(serializers.ModelSerializer):

    class Meta:
        model = Course
        fields = '__all__'

from apps.curriculum.models import Lesson


class LessonSerializer(serializers.ModelSerializer):

    class Meta:
        model = Lesson
        fields = '__all__'
