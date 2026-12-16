
from django.contrib import admin
from .models import Quiz, Question, QuizAttempt


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'course',
        'duration_minutes',
        'pass_mark',
        'is_published',
    )

    list_filter = ('is_published', 'course')
    search_fields = ('title', 'course__title')

    inlines = [QuestionInline]


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):

    list_display = (
        'question_text',
        'quiz',
        'correct_answer',
    )

    list_filter = ('quiz', 'correct_answer')
    search_fields = ('question_text',)


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'quiz',
        'score',
        'total_questions',
        'is_passed',
        'started_at',
        'submitted_at',
    )

    list_filter = ('is_passed', 'quiz')
    search_fields = ('student__username', 'quiz__title')

    readonly_fields = (
        'student',
        'quiz',
        'score',
        'total_questions',
        'is_passed',
        'answers',
        'started_at',
        'submitted_at',
    )

    def has_add_permission(self, request):
        return False
