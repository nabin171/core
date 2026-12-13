from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from .models import User

# Register your models here.

extra = (("Pharmacy", {"fields": ("role", "branch")}),)


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    list_display = ["username", "role", "branch", "is_active"]
    fieldsets = DjangoUserAdmin.fieldsets + extra
    add_fieldsets = DjangoUserAdmin.add_fieldsets + extra
