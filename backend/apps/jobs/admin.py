from django.contrib import admin

from apps.jobs.models import JobListing


@admin.register(JobListing)
class JobListingAdmin(admin.ModelAdmin):
    list_display = ("role", "company", "location", "source", "collected_at")
    list_filter = ("source", "collected_at")
    search_fields = ("role", "company", "location", "skills")
    readonly_fields = ("collected_at", "updated_at")

