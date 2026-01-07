from django.contrib import admin

from.models import Employer,Job,Application  


class JobAdmin(admin.ModelAdmin):
    list_display = ['title', 'employer','is_active','created_at']
    list_filter = ['is_active','created_at']
    search_fields = ['title']
    actions = ['activate_jobs', 'deactivate_jobs']

    def activate_jobs(self, request, queryset):
        queryset.update(is_active=True)

    def deactivate_jobs(self,request,queryset):
        queryset.update(is_active=False)

admin.site.register(Employer)
admin.site.register(Job, JobAdmin)
admin.site.register(Application)

# Register your models here.
