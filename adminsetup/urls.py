from django.urls import path
from adminsetup import views

urlpatterns = [
    path('add_job/' , views.add_job , name='add_job'),
    path('edit_job/<slug:job_slug>/', views.edit_job, name='edit_job'),
    path('delete_job/<int:pk>/', views.delete_job, name='delete_job'),


    path('job_list/' , views.job_list , name='job_list'),
    path('job_detail/<slug:job_slug>/' , views.job_detail , name='job_detail'),

    path('job_search/' , views.job_search , name='job_search'),

    path('audit_dashboard/' , views.audit_dashboard , name='audit_dashboard'),
]



