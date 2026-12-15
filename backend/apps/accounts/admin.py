from django.contrib import admin
from .models import UserProfile, Enrollment, LessonProgress

admin.site.register(UserProfile)
admin.site.register(Enrollment)
admin.site.register(LessonProgress)