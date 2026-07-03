from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from apps.accounts.models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Career Profile", {"fields": ("headline", "target_role")}),
    )
    list_display = ("username", "email", "first_name", "last_name", "target_role", "is_staff")
    search_fields = ("username", "email", "first_name", "last_name", "target_role")

