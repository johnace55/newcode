# forms.py
from django import forms
from django.forms import inlineformset_factory
from .models import CustomUserProfile, Education

# forms.py
class CustomUserProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUserProfile
        fields = ['skills', 'min_experience', 'max_experience']
        widgets = {
            'skills': forms.SelectMultiple(attrs={
                'id': 'id_skills',  # important for JS
                'class': 'w-full border rounded-lg px-3 py-2 focus:ring-2 focus:ring-purple-400 outline-none'
            }),
            'min_experience': forms.Select(attrs={'class':'border rounded-lg px-3 py-2 w-full'}),
            'max_experience': forms.Select(attrs={'class':'border rounded-lg px-3 py-2 w-full'}),
        }


class EducationForm(forms.ModelForm):
    class Meta:
        model = Education
        fields = ['degree', 'subject', 'institution', 'start_date', 'end_date']
        widgets = {
            'degree': forms.Select(attrs={'class':'border rounded-lg px-3 py-2 w-full'}),
            'subject': forms.Select(attrs={'class':'border rounded-lg px-3 py-2 w-full'}),
            'institution': forms.TextInput(attrs={'class':'border rounded-lg px-3 py-2 w-full'}),
            'start_date': forms.DateInput(attrs={'type':'date','class':'border rounded-lg px-3 py-2 w-full'}),
            'end_date': forms.DateInput(attrs={'type':'date','class':'border rounded-lg px-3 py-2 w-full'}),
        }

# Inline formset for multiple education entries
EducationFormSet = inlineformset_factory(
    CustomUserProfile,
    Education,
    form=EducationForm,
    extra=1,  # how many empty forms to show
    can_delete=True
)




