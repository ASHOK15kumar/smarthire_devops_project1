from django.db import models
from django.contrib.auth.models import User


class JobApplication(models.Model):
    STATUS_CHOICES = [
        ('applied', 'Applied'),
        ('screening', 'Screening'),
        ('interview', 'Interview'),
        ('offer', 'Offer'),
        ('rejected', 'Rejected'),
        ('ghosted', 'Ghosted'),
    ]

    WORK_MODE_CHOICES = [
        ('remote', 'Remote'),
        ('hybrid', 'Hybrid'),
        ('onsite', 'On-site'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applications')
    company = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    location = models.CharField(max_length=200, blank=True)
    work_mode = models.CharField(max_length=20, choices=WORK_MODE_CHOICES, default='onsite')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='applied')
    applied_date = models.DateField(auto_now_add=True)
    job_url = models.URLField(blank=True)
    salary_range = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)
    follow_up_date = models.DateField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-applied_date']

    def __str__(self):
        return f"{self.role} @ {self.company} — {self.get_status_display()}"


class Interview(models.Model):
    ROUND_CHOICES = [
        ('hr', 'HR Round'),
        ('technical', 'Technical'),
        ('managerial', 'Managerial'),
        ('final', 'Final Round'),
    ]

    application = models.ForeignKey(JobApplication, on_delete=models.CASCADE, related_name='interviews')
    round_type = models.CharField(max_length=20, choices=ROUND_CHOICES)
    scheduled_at = models.DateTimeField()
    notes = models.TextField(blank=True)
    outcome = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.application.company} — {self.get_round_type_display()}"