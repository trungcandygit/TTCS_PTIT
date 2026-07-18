from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User


class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ("Thông tin bổ sung", {"fields": ("phone", "default_address")}),
    )
    list_display = ("username", "email", "phone", "is_staff", "is_active")


admin.site.register(User, UserAdmin)
