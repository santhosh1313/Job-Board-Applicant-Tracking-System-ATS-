# from django.shortcuts import render

# Create your views here.
from django.contrib import messages
from django.contrib.auth.mixins import UserPassesTestMixin, LoginRequiredMixin
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.generic import ListView, DetailView, View
from django.views.decorators.http import require_POST

from .forms import CandidateForm, JobApplicationForm, ApplicationStatusForm
from .models import JobPosting, JobApplication, Candidate


class JobListView(ListView):
    """
    Lists active job postings. Supports GET parameter filtering:
    ?q=<keyword>&location=<remote|onsite>&skill=<skill>
    The heavy lifting for *live* filtering happens client-side in JS,
    but this GET filtering makes the page work even with JS disabled
    and supports shareable/bookmarkable filtered URLs.
    """
    model = JobPosting
    template_name = 'jobs/job_list.html'
    context_object_name = 'jobs'
    paginate_by = 9

    def get_queryset(self):
        qs = JobPosting.objects.filter(is_active=True).select_related('company')
        query = self.request.GET.get('q', '').strip()
        location = self.request.GET.get('location', '').strip()
        skill = self.request.GET.get('skill', '').strip()

        if query:
            qs = qs.filter(title__icontains=query)
        if location == 'remote':
            qs = qs.filter(job_type='REMOTE')
        elif location == 'onsite':
            qs = qs.exclude(job_type='REMOTE')
        if skill:
            qs = qs.filter(required_skills__icontains=skill)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        all_skills = set()
        for job in JobPosting.objects.filter(is_active=True):
            all_skills.update(job.skills_list())
        ctx['all_skills'] = sorted(all_skills)
        ctx['query'] = self.request.GET.get('q', '')
        return ctx


class JobDetailView(DetailView):
    """Shows detailed job description, requirements, and the application form/modal."""
    model = JobPosting
    template_name = 'jobs/job_detail.html'
    context_object_name = 'job'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['candidate_form'] = CandidateForm()
        ctx['application_form'] = JobApplicationForm()
        return ctx


class ApplicationCreateView(View):
    """
    Handles application form submissions from the modal on JobDetailView.
    Creates (or reuses) a Candidate profile by email, then attaches a
    JobApplication linking that candidate to the job.
    """

    def post(self, request, pk):
        job = get_object_or_404(JobPosting, pk=pk, is_active=True)
        candidate_form = CandidateForm(request.POST)
        application_form = JobApplicationForm(request.POST)

        if candidate_form.is_valid() and application_form.is_valid():
            email = candidate_form.cleaned_data['email']
            candidate_defaults = {
                'full_name': candidate_form.cleaned_data['full_name'],
                'phone': candidate_form.cleaned_data['phone'],
                'portfolio_url': candidate_form.cleaned_data['portfolio_url'],
                'skills': candidate_form.cleaned_data['skills'],
            }
            candidate, _ = Candidate.objects.update_or_create(
                email=email, defaults=candidate_defaults
            )
            try:
                with transaction.atomic():
                    application = application_form.save(commit=False)
                    application.job = job
                    application.candidate = candidate
                    application.save()
                messages.success(
                    request,
                    f"Application submitted for {job.title}! We'll be in touch."
                )
            except IntegrityError:
                messages.warning(
                    request,
                    "You've already applied to this job with this email address."
                )
            return redirect('jobs:job_detail', pk=job.pk)

        ctx = {
            'job': job,
            'candidate_form': candidate_form,
            'application_form': application_form,
            'show_modal_errors': True,
        }
        return render(request, 'jobs/job_detail.html', ctx)


def staff_check(user):
    return user.is_authenticated and user.is_staff


class RecruiterDashboardView(LoginRequiredMixin, UserPassesTestMixin, View):
    """
    Staff-only view allowing recruiters to filter applications by job
    and update status stages via the pipeline dashboard.
    """
    login_url = '/admin/login/'

    def test_func(self):
        return self.request.user.is_staff

    def get(self, request):
        job_filter = request.GET.get('job', '')
        applications = JobApplication.objects.select_related('job', 'candidate', 'job__company')

        if job_filter:
            applications = applications.filter(job_id=job_filter)

        stages = ['APPLIED', 'REVIEW', 'SHORTLIST', 'REJECTED']
        pipeline = {stage: [] for stage in stages}
        for app in applications:
            pipeline[app.status].append(app)

        ctx = {
            'pipeline': pipeline,
            'status_choices': JobApplication.STATUS_STAGES,
            'jobs': JobPosting.objects.all(),
            'selected_job': job_filter,
        }
        return render(request, 'jobs/recruiter_dashboard.html', ctx)


@login_required
@user_passes_test(staff_check)
@require_POST
def update_application_status(request, pk):
    """Quick-action status update button target on the recruiter dashboard."""
    application = get_object_or_404(JobApplication, pk=pk)
    new_status = request.POST.get('status')
    valid_statuses = dict(JobApplication.STATUS_STAGES)

    if new_status in valid_statuses:
        application.status = new_status
        application.save(update_fields=['status'])
        messages.success(
            request,
            f"Moved {application.candidate.full_name} to '{valid_statuses[new_status]}'."
        )
    else:
        messages.error(request, "Invalid status.")

    redirect_url = reverse('jobs:recruiter_dashboard')
    job_filter = request.POST.get('job', '')
    if job_filter:
        redirect_url += f'?job={job_filter}'
    return redirect(redirect_url)

from django.views.generic import TemplateView


class MyApplicationsView(TemplateView):

    template_name = "jobs/my_applications.html"


    def get(self, request):

        email = request.GET.get("email")

        applications = None


        if email:

            applications = (
                JobApplication.objects
                .filter(candidate__email=email)
                .select_related(
                    "job",
                    "job__company",
                    "candidate"
                )
            )


        return render(
            request,
            self.template_name,
            {
                "applications": applications,
                "email": email
            }
        )

from .forms import JobPostingForm
class CreateJobView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    View
):

    def test_func(self):
        return self.request.user.is_staff


    def get(self, request):

        form = JobPostingForm()

        return render(
            request,
            "jobs/create_job.html",
            {"form":form}
        )


    def post(self, request):

        form = JobPostingForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Job posted successfully"
            )

            return redirect(
                "jobs:recruiter_dashboard"
            )


        return render(
            request,
            "jobs/create_job.html",
            {"form":form}
        )