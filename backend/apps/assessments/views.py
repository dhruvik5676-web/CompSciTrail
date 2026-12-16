
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.utils import timezone
from apps.accounts.models import Enrollment
from .models import Quiz, QuizAttempt


@login_required
def quiz_list(request):
    enrolled_course_ids = Enrollment.objects.filter(
        student=request.user,
        is_active=True
    ).values_list('course_id', flat=True)

    quizzes = Quiz.objects.filter(
        course_id__in=enrolled_course_ids,
        is_published=True
    ).order_by('-created_at')

    return render(request, 'assessments/quiz_list.html', {
        'quizzes': quizzes
    })



@login_required
def start_quiz(request, quiz_id):
    quiz = get_object_or_404(
        Quiz,
        id=quiz_id,
        is_published=True
    )

    is_enrolled = Enrollment.objects.filter(
        student=request.user,
        course=quiz.course,
        is_active=True
    ).exists()

    if not is_enrolled:
        messages.error(request, 'You are not enrolled in this course.')
        return redirect('quiz_list')

    questions = list(quiz.questions.all())

    if not questions:
        messages.error(request, 'This quiz has no questions yet.')
        return redirect('quiz_list')

    if request.method == 'POST':

        attempt = get_object_or_404(
            QuizAttempt,
            id=request.POST.get('attempt_id'),
            student=request.user,
            quiz=quiz
        )

        # Prevent submitting an already completed attempt.
        if attempt.submitted_at is not None:
            return redirect('quiz_result', attempt_id=attempt.id)

        # Check the server-side time limit.
        elapsed = timezone.now() - attempt.started_at

        if elapsed.total_seconds() > quiz.duration_minutes * 60:
            attempt.submitted_at = timezone.now()
            attempt.save(update_fields=['submitted_at'])

            messages.error(request, 'Your quiz time has expired.')
            return redirect('quiz_result', attempt_id=attempt.id)

        answers = {}
        score = 0

        for question in questions:
            selected_answer = request.POST.get(
                f'question_{question.id}', ''
            )

            if selected_answer in ['A', 'B', 'C', 'D']:
                answers[str(question.id)] = selected_answer

            if selected_answer == question.correct_answer:
                score += 1

        attempt.score = score
        attempt.total_questions = len(questions)
        attempt.is_passed = (
            (score / len(questions)) * 100 >= quiz.pass_mark
        )
        attempt.answers = answers
        attempt.submitted_at = timezone.now()

        attempt.save()

        return redirect('quiz_result', attempt_id=attempt.id)

    # Create an attempt when the student starts the quiz.
    attempt = QuizAttempt.objects.create(
        student=request.user,
        quiz=quiz,
        total_questions=len(questions)
    )

    
    remaining_seconds = max(
        0,
        int(
            quiz.duration_minutes * 60
            - (timezone.now() - attempt.started_at).total_seconds()
        )
    )

    return render(request, 'assessments/start_quiz.html', {
        'quiz': quiz,
        'questions': questions,
        'attempt': attempt,
        'remaining_seconds': remaining_seconds
    })




@login_required
def quiz_result(request, attempt_id):
    attempt = get_object_or_404(
        QuizAttempt,
        id=attempt_id,
        student=request.user
    )

    percentage = (
        (attempt.score / attempt.total_questions) * 100
        if attempt.total_questions else 0
    )

    return render(request, 'assessments/quiz_result.html', {
        'attempt': attempt,
        'percentage': round(percentage, 2)
    })

@login_required
def quiz_history(request):

    attempts = QuizAttempt.objects.filter(
        student=request.user,
        submitted_at__isnull=False
    ).select_related(
        'quiz',
        'quiz__course'
    ).order_by('-submitted_at')

    return render(request, 'assessments/quiz_history.html', {
        'attempts': attempts
    })

@login_required
def performance_report(request):
    attempts = QuizAttempt.objects.filter(
        student=request.user,
        submitted_at__isnull=False
    ).select_related(
        'quiz',
        'quiz__course'
    ).order_by('-submitted_at')

    total_attempts = attempts.count()

    passed_quizzes = attempts.filter(is_passed=True).count()

    failed_quizzes = total_attempts - passed_quizzes

    valid_attempts = [
        attempt for attempt in attempts
        if attempt.total_questions > 0
    ]

    average_score = (
        round(
            sum(
                (attempt.score / attempt.total_questions) * 100
                for attempt in valid_attempts
            ) / len(valid_attempts),
            2
        )
        if valid_attempts else 0
    )

    best_score = max(
        (
            round((attempt.score / attempt.total_questions) * 100, 2)
            for attempt in valid_attempts
        ),
        default=0
    )

    context = {
        'attempts': attempts,
        'total_attempts': total_attempts,
        'passed_quizzes': passed_quizzes,
        'failed_quizzes': failed_quizzes,
        'average_score': average_score,
        'best_score': best_score,
    }

    return render(
        request,
        'assessments/performance_report.html',
        context
    )

