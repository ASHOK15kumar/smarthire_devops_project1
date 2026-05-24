from django import forms
from .models import JobApplication, Interview


class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        exclude = ['user', 'applied_date', 'updated_at']
        widgets = {
            'company': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Google'}),
            'role': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Backend Engineer'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Bengaluru'}),
            'work_mode': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'job_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://...'}),
            'salary_range': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 6-8 LPA'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Any notes...'}),
            'follow_up_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }


class InterviewForm(forms.ModelForm):
    class Meta:
        model = Interview
        exclude = ['application']
        widgets = {
            'round_type': forms.Select(attrs={'class': 'form-select'}),
            'scheduled_at': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'outcome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Cleared, Rejected'}),
        }