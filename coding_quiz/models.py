from django.db import models
from django.db.models.manager import Manager
from django.contrib.auth import get_user_model
from django.utils.text import slugify
from django.urls import reverse
from django.core.validators import FileExtensionValidator
from django.conf import settings
import uuid
import os

User = get_user_model()

class CodingQuiz(models.Model):
    challenges: Manager["CodingChallenge"]
    SUBJECT_CHOICES = [
        ('python', 'Python'),
        ('javascript', 'JavaScript'),
        ('sql', 'SQL'),
        ('java', 'Java'),
        ('cpp', 'C++'),
        ('c', 'C'),
        ('csharp', 'C#'),
        ('go', 'Go'),
        ('rust', 'Rust'),
        ('php', 'PHP'),
        ('ruby', 'Ruby'),
    ]
    
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]
    
    SETUP_METHOD_CHOICES = [
        ('schema_text', 'Schema Text'),
        ('uploaded_file', 'Uploaded File'),
        ('both', 'Both (File + Schema)'),
        ('none', 'None'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True)
    subject = models.CharField(max_length=20, choices=SUBJECT_CHOICES, default='python')
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='easy')
    time_limit = models.PositiveIntegerField(default=60, help_text="Time limit in minutes")
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_quizzes')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Database setup fields for SQL quizzes
    database_setup_method = models.CharField(
        max_length=20, 
        choices=SETUP_METHOD_CHOICES, 
        default='none',
        help_text="How to initialize the database for SQL challenges"
    )
    database_schema = models.TextField(
        blank=True,
        help_text="SQL commands to set up database schema and sample data (CREATE TABLE, INSERT, etc.)"
    )
    database_file = models.FileField(
        upload_to='quiz_databases/',
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['sql', 'db', 'sqlite', 'sqlite3'])],
        help_text="Upload .sql script or .db/.sqlite database file"
    )
    
    class Meta:
        verbose_name = "Coding Quiz"
        verbose_name_plural = "Coding Quizzes"
        ordering = ['-created_at']
    
    challenges: Manager["CodingChallenge"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(str(self.title))
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.title} ({str(self.subject).upper()})"
    
    def get_absolute_url(self):
        return reverse('coding_quiz:quiz_detail', kwargs={'slug': self.slug})
    
    def get_challenges_count(self):
        return self.challenges.count()


class CodingChallenge(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    quiz = models.ForeignKey(CodingQuiz, on_delete=models.CASCADE, related_name='challenges')
    question_number = models.PositiveIntegerField()
    title = models.CharField(max_length=200)
    question_text = models.TextField()
    starter_code = models.TextField(blank=True, help_text="Initial code template for students")
    # Legacy fields for backward compatibility
    expected_output = models.TextField(blank=True, help_text="Legacy: Expected output for main test case")
    test_input = models.TextField(blank=True, help_text="Legacy: Input data for main test case")
    
    # Enhanced test cases system
    test_cases = models.JSONField(
        default=list, 
        help_text="List of test cases with input, expected_output, is_hidden, points, description"
    )
    points = models.PositiveIntegerField(default=10)
    
    # Problem quality enhancements
    difficulty_rating = models.CharField(
        max_length=20,
        choices=[
            ('beginner', 'Beginner'),
            ('easy', 'Easy'), 
            ('medium', 'Medium'),
            ('hard', 'Hard'),
            ('expert', 'Expert')
        ],
        default='easy'
    )
    tags = models.JSONField(default=list, help_text="Problem tags like 'arrays', 'sorting', 'dp'")
    hints = models.JSONField(default=list, help_text="List of progressive hints")
    explanation = models.TextField(blank=True, help_text="Editorial explanation of the solution")
    time_complexity = models.CharField(max_length=50, blank=True, help_text="Expected time complexity like O(n)")
    space_complexity = models.CharField(max_length=50, blank=True, help_text="Expected space complexity like O(1)")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Coding Challenge"
        verbose_name_plural = "Coding Challenges"
        ordering = ['quiz', 'question_number']
        unique_together = ['quiz', 'question_number']
    
    def __str__(self):
        return f"{self.quiz.title} - Q{self.question_number}: {self.title}"


class CodingSubmission(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='coding_submissions')
    challenge = models.ForeignKey(CodingChallenge, on_delete=models.CASCADE, related_name='submissions')
    user_code = models.TextField()
    output = models.TextField(blank=True)
    error_message = models.TextField(blank=True)
    is_correct = models.BooleanField(default=False)
    execution_time = models.FloatField(null=True, blank=True, help_text="Execution time in seconds")
    memory_usage = models.FloatField(null=True, blank=True, help_text="Memory usage in MB")
    score = models.PositiveIntegerField(default=0)
    
    # Enhanced test case results
    test_results = models.JSONField(
        default=list,
        help_text="Detailed results for each test case: [{passed: bool, output: str, expected: str, time: float, error: str}]"
    )
    passed_test_cases = models.PositiveIntegerField(default=0)
    total_test_cases = models.PositiveIntegerField(default=0)
    
    submitted_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Coding Submission"
        verbose_name_plural = "Coding Submissions"
        ordering = ['-submitted_at']
        unique_together = ['user', 'challenge']
    
    def __str__(self):
        return f"{self.user.username} - {self.challenge.title} - {'✓' if self.is_correct else '✗'}"


class CodingQuizAttempt(models.Model):
    STATUS_CHOICES = [
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('expired', 'Expired'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quiz_attempts')
    quiz = models.ForeignKey(CodingQuiz, on_delete=models.CASCADE, related_name='attempts')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='in_progress')
    start_time = models.DateTimeField(auto_now_add=True)
    end_time = models.DateTimeField(null=True, blank=True)
    total_score = models.PositiveIntegerField(default=0)
    max_possible_score = models.PositiveIntegerField(default=0)
    percentage = models.FloatField(default=0.0)
    
    class Meta:
        verbose_name = "Quiz Attempt"
        verbose_name_plural = "Quiz Attempts"
        ordering = ['-start_time']
        # Removed unique_together to allow retakes - each attempt will be tracked separately
    
    def __str__(self):
        return f"{self.user.username} - {self.quiz.title} - {self.percentage:.1f}%"
    
    def calculate_score(self):
        submissions = CodingSubmission.objects.filter(
            user=self.user,
            challenge__quiz=self.quiz
        )
        self.total_score = sum(int(submission.score) for submission in submissions)
        self.max_possible_score = sum(int(challenge.points) for challenge in self.quiz.challenges.all())
        if self.max_possible_score > 0:
            self.percentage = (self.total_score / self.max_possible_score) * 100
        self.save()


class CodingQuizReport(models.Model):
    RECIPIENT_CHOICES = [
        ('student', 'Student'),
        ('parent', 'Parent'),
        ('hod', 'Head of Department'),
        ('teacher', 'Teacher'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    attempt = models.ForeignKey(CodingQuizAttempt, on_delete=models.CASCADE, related_name='reports')
    recipient_type = models.CharField(max_length=20, choices=RECIPIENT_CHOICES)
    recipient_email = models.EmailField()
    pdf_path = models.FileField(upload_to='coding_quiz_reports/', blank=True)
    sent_at = models.DateTimeField(null=True, blank=True)
    is_sent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Quiz Report"
        verbose_name_plural = "Quiz Reports"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Report for {self.attempt.user.username} - {self.attempt.quiz.title} - {self.recipient_type}"


class StudentDailyProgress(models.Model):
    student = models.ForeignKey(
        'accounts.Student',
        on_delete=models.CASCADE,
        related_name='daily_progresses',
    )
    date = models.DateField()
    quizzes_taken = models.PositiveIntegerField(default=0)
    questions_answered = models.PositiveIntegerField(default=0)
    correct_answers = models.PositiveIntegerField(default=0)
    accuracy_percentage = models.FloatField(default=0.0)
    last_activity_time = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Student Daily Progress"
        verbose_name_plural = "Student Daily Progress"
        ordering = ["-date"]
        unique_together = ("student", "date")

    def __str__(self):
        return f"{self.student.student.get_full_name} - {self.date}"


class SolutionComparison(models.Model):
    """Store and compare different solutions for the same challenge"""
    challenge = models.ForeignKey(CodingChallenge, on_delete=models.CASCADE, related_name='solution_comparisons')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='solution_comparisons')
    original_submission = models.ForeignKey(CodingSubmission, on_delete=models.CASCADE, related_name='comparisons')
    compared_solutions = models.JSONField(
        default=list,
        help_text="List of anonymized solutions to compare with: [{code: str, performance: {}, approach: str}]"
    )
    viewed_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Solution Comparison"
        verbose_name_plural = "Solution Comparisons"
        unique_together = ['user', 'challenge']
    
    def __str__(self):
        return f"{self.user.username} - {self.challenge.title} comparison"


class ChallengeDiscussion(models.Model):
    """Discussion threads for coding challenges"""
    DISCUSSION_TYPES = [
        ('question', 'Question'),
        ('hint', 'Hint Request'),
        ('solution', 'Solution Discussion'),
        ('bug', 'Bug Report'),
        ('optimization', 'Optimization'),
    ]
    
    challenge = models.ForeignKey(CodingChallenge, on_delete=models.CASCADE, related_name='discussions')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='challenge_discussions')
    discussion_type = models.CharField(max_length=20, choices=DISCUSSION_TYPES, default='question')
    title = models.CharField(max_length=200)
    content = models.TextField()
    code_snippet = models.TextField(blank=True, help_text="Optional code snippet")
    is_solved = models.BooleanField(default=False)
    upvotes = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Challenge Discussion"
        verbose_name_plural = "Challenge Discussions"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.challenge.title} - {self.title}"


class DiscussionReply(models.Model):
    """Replies to challenge discussions"""
    discussion = models.ForeignKey(ChallengeDiscussion, on_delete=models.CASCADE, related_name='replies')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='discussion_replies')
    content = models.TextField()
    code_snippet = models.TextField(blank=True)
    is_solution = models.BooleanField(default=False)
    upvotes = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Discussion Reply"
        verbose_name_plural = "Discussion Replies"
        ordering = ['created_at']
    
    def __str__(self):
        return f"Reply to {self.discussion.title} by {self.user.username}"
