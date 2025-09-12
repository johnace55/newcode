from django import forms
from adminsetup.models import JobPosting

class AddJobForm(forms.ModelForm):

    class Meta:
        model = JobPosting
        fields = ['title' , 'company_name' , 'description' , 'skills' , 'state' , 'city' , 'min_salary' , 'max_salary' , 'job_type' , 'is_active']

        widgets = {
            'skills': forms.SelectMultiple(attrs={
                'id':'id_skills',
                'class': 'border rounded-lg px-3 py-2 focus:ring-2 focus:ring-purple-400 outline-none w-full',  # This activates Select2
            }),
        }




