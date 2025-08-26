from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.core.paginator import Paginator
import json
from datetime import timedelta

from .models import CodingQuiz, CodingChallenge, CodingSubmission, CodingQuizAttempt, CodingQuizReport
from .utils import SafeCodeExecutor, check_output_match
from .forms import ReportShareForm


@login_required
def quiz_list(request):
    """Display list of all active coding quizzes"""
    quizzes = CodingQuiz.objects.filter(is_active=True)
    
    # Filter by subject if specified
    subject_filter = request.GET.get('subject')
    if subject_filter:
        quizzes = quizzes.filter(subject=subject_filter)
    
    # Filter by difficulty if specified
    difficulty_filter = request.GET.get('difficulty')
    if difficulty_filter:
        quizzes = quizzes.filter(difficulty=difficulty_filter)
    
    # Pagination
    paginator = Paginator(quizzes, 12)  # Show 12 quizzes per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Get user's attempts for these quizzes
    user_attempts = {}
    if request.user.is_authenticated:
        attempts = CodingQuizAttempt.objects.filter(
            user=request.user,
            quiz__in=[quiz.id for quiz in page_obj]
        )
        user_attempts = {attempt.quiz.id: attempt for attempt in attempts}
    
    context = {
        'page_obj': page_obj,
        'user_attempts': user_attempts,
        'subjects': CodingQuiz.SUBJECT_CHOICES,
        'difficulties': CodingQuiz.DIFFICULTY_CHOICES,
        'current_subject': subject_filter,
        'current_difficulty': difficulty_filter,
    }
    
    return render(request, 'coding_quiz/quiz_list.html', context)


@login_required
def quiz_detail(request, slug):
    """Display quiz details and start quiz"""
    quiz = get_object_or_404(CodingQuiz, slug=slug, is_active=True)
    
    # Check if user has an existing attempt
    try:
        attempt = CodingQuizAttempt.objects.get(user=request.user, quiz=quiz)
        if attempt.status == 'completed':
            # Show results page
            return redirect('coding_quiz:quiz_results', slug=slug)
        elif attempt.status == 'expired':
            messages.warning(request, "Your previous attempt expired. Starting a new attempt.")
            attempt.delete()
            attempt = None
    except CodingQuizAttempt.DoesNotExist:
        attempt = None
    
    challenges = quiz.challenges.all().order_by('question_number')
    
    context = {
        'quiz': quiz,
        'challenges': challenges,
        'attempt': attempt,
        'challenge_count': challenges.count(),
    }
    
    return render(request, 'coding_quiz/quiz_detail.html', context)


@login_required
def start_quiz(request, slug):
    """Start a new quiz attempt"""
    quiz = get_object_or_404(CodingQuiz, slug=slug, is_active=True)
    
    # Check if user already has an active attempt
    existing_attempt = CodingQuizAttempt.objects.filter(
        user=request.user, 
        quiz=quiz, 
        status='in_progress'
    ).first()
    
    if existing_attempt:
        # Continue existing attempt
        first_challenge = quiz.challenges.first()
        if first_challenge:
            return redirect('coding_quiz:challenge_view', 
                          quiz_slug=slug, 
                          challenge_number=first_challenge.question_number)
    
    # Create new attempt
    attempt = CodingQuizAttempt.objects.create(
        user=request.user,
        quiz=quiz,
        max_possible_score=sum(challenge.points for challenge in quiz.challenges.all())
    )
    
    messages.success(request, f"Quiz '{quiz.title}' started! You have {quiz.time_limit} minutes.")
    
    # Redirect to first challenge
    first_challenge = quiz.challenges.first()
    if first_challenge:
        return redirect('coding_quiz:challenge_view', 
                      quiz_slug=slug, 
                      challenge_number=first_challenge.question_number)
    else:
        messages.error(request, "This quiz has no challenges yet.")
        return redirect('coding_quiz:quiz_list')


@login_required
def challenge_view(request, quiz_slug, challenge_number):
    """Display individual challenge with code editor"""
    quiz = get_object_or_404(CodingQuiz, slug=quiz_slug, is_active=True)
    challenge = get_object_or_404(CodingChallenge, quiz=quiz, question_number=challenge_number)
    
    # Get latest active attempt, or create a new one if retaking
    attempt = CodingQuizAttempt.objects.filter(
        user=request.user,
        quiz=quiz,
        status='in_progress'
    ).order_by('-start_time').first()
    if not attempt:
        attempt = CodingQuizAttempt.objects.create(
            user=request.user,
            quiz=quiz,
            max_possible_score=sum(c.points for c in quiz.challenges.all())
        )
    
    # Check if attempt is expired
    if attempt.start_time + timedelta(minutes=quiz.time_limit) < timezone.now():
        attempt.status = 'expired'
        attempt.save()
        messages.error(request, "Time limit exceeded. Quiz attempt expired.")
        return redirect('coding_quiz:quiz_list')
    
    # Get existing submission if any
    try:
        submission = CodingSubmission.objects.get(user=request.user, challenge=challenge)
    except CodingSubmission.DoesNotExist:
        submission = None
    
    # Get all challenges for navigation
    all_challenges = quiz.challenges.all().order_by('question_number')
    
    # Find next and previous challenges
    next_challenge = None
    previous_challenge = None
    for ch in all_challenges:
        if ch.question_number > challenge.question_number and not next_challenge:
            next_challenge = ch
        elif ch.question_number < challenge.question_number:
            previous_challenge = ch  # Will keep updating to get the last one before current
    
    # Calculate time remaining
    time_remaining = (attempt.start_time + timedelta(minutes=quiz.time_limit) - timezone.now()).total_seconds()
    time_remaining = max(0, time_remaining)  # Don't go negative
    
    context = {
        'quiz': quiz,
        'challenge': challenge,
        'submission': submission,
        'attempt': attempt,
        'all_challenges': all_challenges,
        'next_challenge': next_challenge,
        'previous_challenge': previous_challenge,
        'time_remaining': int(time_remaining),
        'starter_code': challenge.starter_code or f"# {challenge.title}\n# Write your solution here\n\n",
    }
    
    return render(request, 'coding_quiz/challenge_view.html', context)


@csrf_exempt
@login_required
@require_http_methods(["POST"])
def run_code(request):
    """AJAX endpoint to run code and return output"""
    try:
        data = json.loads(request.body)
        code = data.get('code', '')
        challenge_id = data.get('challenge_id', '')
        
        challenge = get_object_or_404(CodingChallenge, id=challenge_id)
        
        # Execute code safely
        executor = SafeCodeExecutor(timeout=5)
        
        if challenge.quiz.subject == 'python':
            result = executor.execute_python_code(code, challenge.test_input)
        elif challenge.quiz.subject == 'sql':
            result = executor.execute_sql_code(code, challenge.quiz)
        else:
            result = {
                'output': '',
                'error': 'Unsupported language',
                'success': False,
                'execution_time': 0
            }
        
        return JsonResponse({
            'success': result['success'],
            'output': result['output'],
            'error': result['error'],
            'execution_time': result['execution_time'],
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'output': '',
            'error': f"Server error: {str(e)}",
            'execution_time': 0,
        })


@csrf_exempt
@login_required
@require_http_methods(["POST"])
def submit_solution(request):
    """AJAX endpoint to submit solution for a challenge"""
    try:
        data = json.loads(request.body)
        code = data.get('code', '')
        challenge_id = data.get('challenge_id', '')
        
        challenge = get_object_or_404(CodingChallenge, id=challenge_id)
        
        # Get user's quiz attempt
        attempt = get_object_or_404(CodingQuizAttempt, user=request.user, quiz=challenge.quiz)
        
        # Execute code
        executor = SafeCodeExecutor(timeout=10)
        
        if challenge.quiz.subject == 'python':
            result = executor.execute_python_code(code, challenge.test_input)
        elif challenge.quiz.subject == 'sql':
            result = executor.execute_sql_code(code, challenge.quiz)
        else:
            result = {'output': '', 'error': 'Language not supported yet', 'success': False}
        
        # Check if output matches expected
        is_correct = False
        feedback = ""
        score = 0
        
        if result['success'] and not result['error']:
            is_correct, feedback = check_output_match(
                challenge.expected_output, 
                result['output']
            )
            if is_correct:
                score = challenge.points
        else:
            feedback = result['error']
        
        # Create or update submission
        submission, created = CodingSubmission.objects.update_or_create(
            user=request.user,
            challenge=challenge,
            defaults={
                'user_code': code,
                'output': result['output'],
                'error_message': result.get('error', ''),
                'is_correct': is_correct,
                'execution_time': result.get('execution_time', 0),
                'score': score,
            }
        )
        
        # Update attempt score
        attempt.calculate_score()
        
        return JsonResponse({
            'success': True,
            'is_correct': is_correct,
            'score': score,
            'feedback': feedback,
            'output': result['output'],
            'total_score': attempt.total_score,
            'percentage': attempt.percentage,
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': f"Submission error: {str(e)}",
        })


@login_required
def submit_quiz(request, slug):
    """Submit entire quiz and show results"""
    quiz = get_object_or_404(CodingQuiz, slug=slug)
    attempt = get_object_or_404(CodingQuizAttempt, user=request.user, quiz=quiz)
    
    if attempt.status != 'completed':
        attempt.status = 'completed'
        attempt.end_time = timezone.now()
        attempt.calculate_score()
        attempt.save()
        
        messages.success(request, f"Quiz completed! Your score: {attempt.percentage:.1f}%")
    
    return redirect('coding_quiz:quiz_results', slug=slug)


@login_required
def quiz_results(request, slug):
    """Display quiz results and options to share report"""
    quiz = get_object_or_404(CodingQuiz, slug=slug)
    attempt = get_object_or_404(CodingQuizAttempt, user=request.user, quiz=quiz)
    
    # Get all submissions for this attempt
    submissions = CodingSubmission.objects.filter(
        user=request.user,
        challenge__quiz=quiz
    ).select_related('challenge').order_by('challenge__question_number')
    
    # Handle report sharing form
    if request.method == 'POST':
        form = ReportShareForm(request.POST)
        if form.is_valid():
            # Create and send report (implement later)
            messages.success(request, "Report sharing request submitted!")
            return redirect('coding_quiz:quiz_results', slug=slug)
    else:
        form = ReportShareForm()
    
    context = {
        'quiz': quiz,
        'attempt': attempt,
        'submissions': submissions,
        'form': form,
    }
    
    return render(request, 'coding_quiz/quiz_results.html', context)
