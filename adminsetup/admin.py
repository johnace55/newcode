from django.contrib import admin
from adminsetup.models import JobPosting

# Register your models here.

class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'job_slug': ('title',)}
    list_display = ['title' , 'company_name' , 'state' , 'job_type' , 'is_active']
    search_fields = ['title' , 'company_name' , 'state' , 'job_type' , 'city']

admin.site.register(JobPosting , CategoryAdmin)



