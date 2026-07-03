from django.contrib import admin

from apps.resumes.models import Resume


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "processing_status", "uploaded_at")
    list_filter = ("processing_status", "uploaded_at")
    search_fields = ("title", "original_filename", "user__username", "user__email")
    readonly_fields = ("uploaded_at", "updated_at")

