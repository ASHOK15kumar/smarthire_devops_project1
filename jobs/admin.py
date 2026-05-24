from django.contrib import admin
from .models import JobApplication, Interview


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ['company', 'role', 'status', 'work_mode', 'applied_date', 'user']
    list_filter = ['status', 'work_mode']
    search_fields = ['company', 'role']


@admin.register(Interview)
class InterviewAdmin(admin.ModelAdmin):
    list_display = ['application', 'round_type', 'scheduled_at', 'outcome']
    list_filter = ['round_type']
