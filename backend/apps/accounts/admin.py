from django.contrib import admin
from .models import UserProfile, Enrollment, LessonProgress
from .models import Wishlist

admin.site.register(UserProfile)
admin.site.register(Enrollment)
admin.site.register(LessonProgress)
@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'course',
        'added_at',
    )

    search_fields = (
        'student__username',
        'course__title',
    )

    list_filter = (
        'added_at',
    )

    readonly_fields = (
        'added_at',
    )