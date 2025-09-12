from django.shortcuts import render , redirect , get_object_or_404
from django.contrib.auth.decorators import login_required , user_passes_test
from accounts.views import check_admin_perms
from adminsetup.models import JobPosting
from adminsetup.forms import AddJobForm
from django.template.defaultfilters import slugify
from django.utils import timezone
from django.core.paginator import Paginator
from django.db.models import Q
from easyaudit.models import CRUDEvent, LoginEvent, RequestEvent




# Create your views here.


@login_required
@user_passes_test(check_admin_perms)
def add_job(request):

    if request.method == 'POST':
        form = AddJobForm(request.POST)
        
        if form.is_valid():
            job = form.save(commit=False)
            job.save()
            form.save_m2m()
            timestamp = timezone.now().strftime('%Y%m%d%H%M%S')
            job.job_slug = f"{slugify(job.title)}-{job.pk}-{timestamp}"
            job.save()
            return redirect('job_list')
    else:

        form = AddJobForm()

    context = {
        'form':form,
    }

    return render(request , 'adminsetup/add_job.html' , context)


@login_required
@user_passes_test(check_admin_perms)
def edit_job(request , job_slug):


    job_object = get_object_or_404(JobPosting , job_slug=job_slug)

    if request.method == 'POST':
        form = AddJobForm(request.POST , instance=job_object)
        
        if form.is_valid():
            job = form.save(commit=False)
            job.save()
            form.save_m2m()
            timestamp = timezone.now().strftime('%Y%m%d%H%M%S')
            job.job_slug = f"{slugify(job.title)}-{job.pk}-{timestamp}"
            job.save()
            
            return redirect('job_list')
    else:

        form = AddJobForm(instance=job_object)

    context = {
        'form':form,
        'job_slug': job_object.job_slug,
    }


    return render(request , 'adminsetup/edit_job.html' ,context)


@login_required
@user_passes_test(check_admin_perms)
def delete_job(request , pk):

    job = JobPosting.objects.get(pk=pk)
    job.delete()
    return redirect('job_list')
    




def job_list(request):

    

    all_jobs = JobPosting.objects.filter(is_active=True).order_by('-posted_at')

    # Pagination: 5 jobs per page
    paginator = Paginator(all_jobs, 3)
    page_number = request.GET.get('page')  # get page number from URL
    page_obj = paginator.get_page(page_number)

    context = {
        'all_jobs':all_jobs,
        'page_obj': page_obj,
    }
    return render(request , 'adminsetup/job_list.html' , context)


def job_detail(request, job_slug):
    job = get_object_or_404(JobPosting, job_slug=job_slug)

    context = {
        'job': job
    }
    return render(request, 'adminsetup/job_detail.html', context) 


def job_search(request):
    keyword = request.GET.get('keyword', '').strip()      
    location = request.GET.get('location', '').strip()  

    jobs = JobPosting.objects.all()

    if keyword:
        jobs = jobs.filter(
            Q(title__icontains=keyword) |
            Q(description__icontains=keyword) |
            Q(company_name__icontains=keyword) |
            Q(skills__name__icontains=keyword)  
        ).distinct()

    if location:
        jobs = jobs.filter(
            Q(city__icontains=location) |
            Q(state__icontains=location)
        )

    context = {
        'jobs': jobs
    }

    return render(request, 'adminsetup/search_results.html', context)



@login_required
@user_passes_test(check_admin_perms)
def audit_dashboard(request):
    crud_events = CRUDEvent.objects.all().order_by('-datetime')[:30]
    login_events = LoginEvent.objects.all().order_by('-datetime')[:30]
    request_events = RequestEvent.objects.all().order_by('-datetime')[:30]
    
    context = {
        'crud_events': crud_events,
        'login_events': login_events,
        'request_events': request_events,
    }
    return render(request, 'adminsetup/audit_dashboard.html', context)



