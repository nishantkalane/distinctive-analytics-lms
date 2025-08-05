from django import forms
from .models import CodingQuiz, CodingChallenge


class ReportShareForm(forms.Form):
    RECIPIENT_CHOICES = [
        ('student', 'Send to Me'),
        ('parent', 'Send to Parent'),
        ('hod', 'Send to HOD'),
        ('teacher', 'Send to Teacher'),
    ]
    
    recipient_type = forms.ChoiceField(
        choices=RECIPIENT_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    recipient_email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'recipient@example.com'})
    )
    message = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Optional message...'})
    )


class CodingQuizForm(forms.ModelForm):
    class Meta:
        model = CodingQuiz
        fields = ['title', 'description', 'subject', 'difficulty', 'time_limit', 'is_active']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'subject': forms.Select(attrs={'class': 'form-control'}),
            'difficulty': forms.Select(attrs={'class': 'form-control'}),
            'time_limit': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class CodingChallengeForm(forms.ModelForm):
    class Meta:
        model = CodingChallenge
        fields = ['question_number', 'title', 'question_text', 'starter_code', 
                 'expected_output', 'test_input', 'points']
        widgets = {
            'question_number': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'question_text': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
            'starter_code': forms.Textarea(attrs={'class': 'form-control', 'rows': 8, 'style': 'font-family: monospace;'}),
            'expected_output': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'style': 'font-family: monospace;'}),
            'test_input': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'style': 'font-family: monospace;'}),
            'points': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }
