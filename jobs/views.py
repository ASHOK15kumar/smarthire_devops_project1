from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib import messages
from django.db.models import Count
from .models import JobApplication, Interview
from .forms import JobApplicationForm, InterviewForm


# ─── Auth ────────────────────────────────────────────────────────────────────

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect('dashboard')
    return render(request, 'jobs/login.html', {'form': form})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = UserCreationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, 'Account created! Welcome to SmartHire.')
        return redirect('dashboard')
    return render(request, 'jobs/register.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


# ─── Dashboard ───────────────────────────────────────────────────────────────

@login_required
def dashboard(request):
    apps = JobApplication.objects.filter(user=request.user)
    stats = {
        'total': apps.count(),
        'applied': apps.filter(status='applied').count(),
        'interview': apps.filter(status='interview').count(),
        'offer': apps.filter(status='offer').count(),
        'rejected': apps.filter(status='rejected').count(),
        'ghosted': apps.filter(status='ghosted').count(),
    }
    recent = apps[:5]
    return render(request, 'jobs/dashboard.html', {'stats': stats, 'recent': recent})


# ─── Job Applications CRUD ────────────────────────────────────────────────────

@login_required
def application_list(request):
    apps = JobApplication.objects.filter(user=request.user)

    # Filter by status
    status_filter = request.GET.get('status')
    if status_filter:
        apps = apps.filter(status=status_filter)

    # Search
    search = request.GET.get('q')
    if search:
        apps = apps.filter(company__icontains=search) | apps.filter(role__icontains=search)

    return render(request, 'jobs/application_list.html', {
        'applications': apps,
        'status_filter': status_filter,
        'search': search,
        'status_choices': JobApplication.STATUS_CHOICES,
    })


@login_required
def application_create(request):
    form = JobApplicationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        app = form.save(commit=False)
        app.user = request.user
        app.save()
        messages.success(request, f'Application to {app.company} added!')
        return redirect('application_list')
    return render(request, 'jobs/application_form.html', {'form': form, 'title': 'Add Application'})


@login_required
def application_detail(request, pk):
    app = get_object_or_404(JobApplication, pk=pk, user=request.user)
    interviews = app.interviews.all()
    return render(request, 'jobs/application_detail.html', {'app': app, 'interviews': interviews})


@login_required
def application_edit(request, pk):
    app = get_object_or_404(JobApplication, pk=pk, user=request.user)
    form = JobApplicationForm(request.POST or None, instance=app)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Application updated!')
        return redirect('application_detail', pk=pk)
    return render(request, 'jobs/application_form.html', {'form': form, 'title': 'Edit Application'})


@login_required
def application_delete(request, pk):
    app = get_object_or_404(JobApplication, pk=pk, user=request.user)
    if request.method == 'POST':
        app.delete()
        messages.success(request, 'Application deleted.')
        return redirect('application_list')
    return render(request, 'jobs/application_confirm_delete.html', {'app': app})


# ─── Interviews ───────────────────────────────────────────────────────────────

@login_required
def interview_add(request, app_pk):
    app = get_object_or_404(JobApplication, pk=app_pk, user=request.user)
    form = InterviewForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        interview = form.save(commit=False)
        interview.application = app
        interview.save()
        messages.success(request, 'Interview round added!')
        return redirect('application_detail', pk=app_pk)
    return render(request, 'jobs/interview_form.html', {'form': form, 'app': app})
