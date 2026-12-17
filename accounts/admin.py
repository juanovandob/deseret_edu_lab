from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User

# Register your models here.
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # User Admin Page -> Add User Form - Override default fields
    add_fieldsets = (
        (None,
         {
            'classes': ('wide',),
            'fields': (
                'username',
                'first_name',
                'last_name',
                'email',
                'password1',
                'password2',)
        }),
    )
# Remove restricted fields from add_fieldsets for non-superusers
    def get_queryset(self, request):
        queryset = super().get_queryset(request)

        if request.user.is_superuser:
            return queryset

        return queryset.filter(is_superuser=False)

    def has_view_permission(self, request, obj=None):
        if obj is not None and obj.is_superuser:
            return request.user.is_superuser

        return super().has_view_permission(request, obj)

    def has_change_permission(self, request, obj=None):
        if obj is not None and obj.is_superuser:
            return request.user.is_superuser

        return super().has_change_permission(request, obj)

    def get_fieldsets(self, request, obj=None):
        fieldsets = super().get_fieldsets(request, obj)

        if request.user.is_superuser:
            return fieldsets

        restricted_fields = {
        "is_superuser",
        "is_staff",
        "user_permissions",
        "groups",
        }

        # Remove restricted fields from fieldsets for non-superusers
        return tuple(
            (
            title,
            {
                **options,
                "fields": tuple(
                    field
                    for field in options["fields"]
                    if field not in restricted_fields
                ),
            },
            )
        for title, options in fieldsets
        )