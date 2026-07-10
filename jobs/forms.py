import re
from django import forms
from .models import Candidate, JobApplication


class CandidateForm(forms.ModelForm):
    """Captures candidate details entered inside the application modal."""

    class Meta:
        model = Candidate
        fields = ['full_name', 'email', 'phone', 'portfolio_url', 'skills']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Jane Doe', 'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control', 'placeholder': 'jane@example.com', 'required': True
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': '+1 555 123 4567', 'required': True
            }),
            'portfolio_url': forms.URLInput(attrs={
                'class': 'form-control', 'placeholder': 'https://your-portfolio.com'
            }),
            'skills': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Python, Django, SQL',
                'maxlength': 200, 'required': True
            }),
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        # Server-side mirror of the client-side phone validation.
        if not re.match(r'^\+?[0-9\s\-()]{7,15}$', phone):
            raise forms.ValidationError("Enter a valid phone number (7-15 digits).")
        return phone

    def clean_skills(self):
        skills = self.cleaned_data['skills']
        if len(skills) > 200:
            raise forms.ValidationError("Skills list is too long (max 200 characters).")
        return skills


class JobApplicationForm(forms.ModelForm):
    """Captures the application-specific fields (cover letter) for a given job."""

    class Meta:
        model = JobApplication
        fields = ['cover_letter']
        widgets = {
            'cover_letter': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 4,
                'placeholder': 'Tell us why you are a great fit for this role...'
            }),
        }


class ApplicationStatusForm(forms.ModelForm):
    """Used by recruiters on the dashboard to move an application through the pipeline."""

    class Meta:
        model = JobApplication
        fields = ['status']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select form-select-sm'}),
        }

from .models import JobPosting


class JobPostingForm(forms.ModelForm):

    class Meta:
        model = JobPosting

        fields = [
            'company',
            'title',
            'job_type',
            'required_skills',
            'salary_range',
            'description',
            'location',
            'application_deadline',
            'is_active'
        ]

        widgets = {
            'company': forms.Select(
                attrs={'class': 'form-control'}
            ),

            'title': forms.TextInput(
                attrs={'class': 'form-control'}
            ),

            'job_type': forms.Select(
                attrs={'class': 'form-control'}
            ),

            'required_skills': forms.TextInput(
                attrs={'class': 'form-control'}
            ),

            'salary_range': forms.TextInput(
                attrs={'class': 'form-control'}
            ),

            'description': forms.Textarea(
                attrs={
                    'class':'form-control',
                    'rows':4
                }
            ),

            'location': forms.TextInput(
                attrs={'class':'form-control'}
            ),

            'application_deadline': forms.DateInput(
                attrs={
                    'class':'form-control',
                    'type':'date'
                }
            ),
        }