from django.shortcuts import render , redirect
from .forms import CustomUserProfileForm, EducationFormSet
from django.contrib.auth.decorators import login_required , user_passes_test
from accounts.views import check_jobseekr_perm


# Create your views here.

@login_required
@user_passes_test(check_jobseekr_perm)
def edit_profile(request):

    profile = request.user.customuserprofile

    if request.method == 'POST':
        profile_form = CustomUserProfileForm(request.POST, instance=profile)
        formset = EducationFormSet(request.POST, instance=profile)

        if profile_form.is_valid() and formset.is_valid():
            profile_form.save()
            formset.save()
            return redirect('jobseeker_profile')  # redirect to profile page
    else:
        profile_form = CustomUserProfileForm(instance=profile)
        formset = EducationFormSet(instance=profile)

    context = {
        'profile_form': profile_form,
        'formset': formset,
    }


    return render(request, 'jobseeker/edit_profile.html' , context) 


