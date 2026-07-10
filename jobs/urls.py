# from django.urls import path
# from . import views

# app_name = 'jobs'

# urlpatterns = [
#     path('', views.JobListView.as_view(), name='job_list'),
#     path('job/<int:pk>/', views.JobDetailView.as_view(), name='job_detail'),
#     path('job/<int:pk>/apply/', views.ApplicationCreateView.as_view(), name='apply'),
#     path('dashboard/', views.RecruiterDashboardView.as_view(), name='recruiter_dashboard'),
#     path('dashboard/application/<int:pk>/status/', views.update_application_status,
#          name='update_status'),
# ]

from django.urls import path
from . import views


app_name = 'jobs'


urlpatterns = [

    path(
        '',
        views.JobListView.as_view(),
        name='job_list'
    ),

    path(
        'job/<int:pk>/',
        views.JobDetailView.as_view(),
        name='job_detail'
    ),

    path(
        'job/<int:pk>/apply/',
        views.ApplicationCreateView.as_view(),
        name='apply'
    ),


    # Candidate application tracking
    path(
        'my-applications/',
        views.MyApplicationsView.as_view(),
        name='my_applications'
    ),


    # Recruiter dashboard
    path(
        'dashboard/',
        views.RecruiterDashboardView.as_view(),
        name='recruiter_dashboard'
    ),


    path(
        'dashboard/application/<int:pk>/status/',
        views.update_application_status,
        name='update_status'
    ),

    path(
    'dashboard/post-job/',
    views.CreateJobView.as_view(),
    name='post_job'
),
]