from django.urls import path
from jobseeker import views

urlpatterns = [
    path('edit_profile/' , views.edit_profile , name='edit_profile')

]
