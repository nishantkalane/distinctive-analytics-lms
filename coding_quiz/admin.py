from django.contrib import admin
from .models import CodingQuiz, CodingChallenge, CodingSubmission, CodingQuizAttempt, CodingQuizReport


class CodingChallengeInline(admin.TabularInline):
    model = CodingChallenge
    extra = 1
    fields = ('question_number', 'title', 'points')
    readonly_fields = ('id',)


@admin.register(CodingQuiz)
class CodingQuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'difficulty', 'time_limit', 'database_setup_method', 'is_active', 'created_by', 'created_at')
    list_filter = ('subject', 'difficulty', 'database_setup_method', 'is_active', 'created_at')
    search_fields = ('title', 'description', 'created_by__username')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [CodingChallengeInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'description', 'subject', 'difficulty')
        }),
        ('Quiz Settings', {
            'fields': ('time_limit', 'is_active')
        }),
        ('Database Setup (SQL Quizzes Only)', {
            'fields': ('database_setup_method', 'database_schema', 'database_file'),
            'description': 'Configure database initialization for SQL challenges. Use schema text for custom setup or upload .sql/.db files.',
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        if not change:  # Only set created_by when creating
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(CodingChallenge)
class CodingChallengeAdmin(admin.ModelAdmin):
    list_display = ('quiz', 'question_number', 'title', 'points', 'created_at')
    list_filter = ('quiz__subject', 'quiz', 'points')
    search_fields = ('title', 'question_text', 'quiz__title')
    ordering = ('quiz', 'question_number')


@admin.register(CodingSubmission)
class CodingSubmissionAdmin(admin.ModelAdmin):
    list_display = ('user', 'challenge', 'is_correct', 'score', 'execution_time', 'submitted_at')
    list_filter = ('is_correct', 'challenge__quiz', 'submitted_at')
    search_fields = ('user__username', 'challenge__title')
    readonly_fields = ('id', 'output', 'error_message', 'execution_time', 'submitted_at')


@admin.register(CodingQuizAttempt)
class CodingQuizAttemptAdmin(admin.ModelAdmin):
    list_display = ('user', 'quiz', 'status', 'percentage', 'total_score', 'start_time', 'end_time')
    list_filter = ('status', 'quiz', 'start_time')
    search_fields = ('user__username', 'quiz__title')
    readonly_fields = ('id', 'start_time', 'total_score', 'max_possible_score', 'percentage')


@admin.register(CodingQuizReport)
class CodingQuizReportAdmin(admin.ModelAdmin):
    list_display = ('attempt', 'recipient_type', 'recipient_email', 'is_sent', 'sent_at', 'created_at')
    list_filter = ('recipient_type', 'is_sent', 'sent_at')
    search_fields = ('attempt__user__username', 'recipient_email')
    readonly_fields = ('id', 'sent_at', 'created_at')
