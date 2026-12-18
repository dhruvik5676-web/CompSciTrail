from django.contrib import admin
from .models import Category, Course, Lesson
from .models import CourseReview
from .models import Tag


admin.site.register(Category)
admin.site.register(Course)
admin.site.register(Lesson)
@admin.register(CourseReview)
class CourseReviewAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'course',
        'rating',
        'created_at',
    )

    list_filter = (
        'rating',
        'created_at',
    )

    search_fields = (
        'student__username',
        'course__title',
        'review',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )
    @admin.register(Tag)
    class TagAdmin(admin.ModelAdmin):
     list_display = ('name',)
     search_fields = ('name',)