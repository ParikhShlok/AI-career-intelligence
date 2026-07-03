from django.contrib import admin

from apps.matching.models import MatchResult


@admin.register(MatchResult)
class MatchResultAdmin(admin.ModelAdmin):
    list_display = ("user", "resume", "job", "match_percentage", "created_at")
    list_filter = ("created_at",)
    search_fields = ("user__username", "resume__title", "job__role", "job__company")
    readonly_fields = ("created_at",)

