# core/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Account
from .forms import CustomUserCreationForm, CustomUserChangeForm # <-- ADD THIS IMPORT

class CustomUserAdmin(UserAdmin):
    # --- ADD THESE TWO LINES ---
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    # ---------------------------
    
    model = User
    # These list_displays will show up as columns in the admin panel
    list_display = ["email", "first_name", "last_name", "user_type", "is_staff"]
    # This adds a filter on the side
    list_filter = ("user_type", "is_staff", "is_active")
    # This makes the fields searchable
    search_fields = ("email", "first_name", "last_name")
    ordering = ("email",)

    # This configures the "Edit User" page
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Personal info", {"fields": ("first_name", "last_name", "user_type")}),
        (
            "Permissions",
            {
                "fields": (
                    "is_active",
                    "is_stop", # <-- TYPO: This should be is_staff
                    "is_superuser",
                    "groups",
                    "user_permissions",
                ),
            },
        ),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )
    
    # --- This fieldset is used for the "Add user" page ---
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password', 'password2', 'first_name', 'last_name', 'user_type')
        }),
    )


# Now we register our User model with our custom admin class
admin.site.register(User, CustomUserAdmin)
admin.site.register(Account)