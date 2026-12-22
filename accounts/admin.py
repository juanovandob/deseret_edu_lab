from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User
from .forms import (CustomUserCreationForm , CustomUserChangeForm)

# Register your models here.
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    #Add custom user creation form for roles from db
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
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
                #'usable_password', 
                'role',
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
            if obj is not None and not obj.is_superuser:
                return (
                    *fieldsets,
                    (
                        "Rol institucional",
                        {
                            "fields": ("role",),
                        },
                    ),
                )

            return fieldsets

        restricted_fields = {
            "is_superuser",
            "is_staff",
            "user_permissions",
            "groups",
        }

        # Remove restricted fields from fieldsets for non-superusers
        filtered_fieldsets = tuple(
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
        #add the institutional role field only when editing
        if obj is not None:
            filtered_fieldsets += (
                (
                    "Rol institucional",
                    {
                        "fields": ("role",),
                    },
                ),
            )
        return filtered_fieldsets

    # Set custom user role to readonly for the user itself
    def get_readonly_fields(self,request,obj=None):
        readonly_fields = super().get_readonly_fields(request,obj)
        if(
            obj is not None
            and obj.pk == request.user.pk
            and not request.user.is_superuser
        ):
            return(*readonly_fields,"is_active")
        return readonly_fields

    # Disable role field for Administrador del sistema. Administrador del sistema cannot change his own role
    def get_form(self, request, obj=None, **kwargs):
        form_class = super().get_form(request, obj, **kwargs)

        if (
            obj is not None
            and obj.pk == request.user.pk
            and not request.user.is_superuser
        ):
            class SelfEditForm(form_class):
                def __init__(self, *args, **kwargs):
                    super().__init__(*args,**kwargs)

                    if "role" in self.fields:
                        self.fields["role"].disabled = True
            return SelfEditForm
        return form_class

    # Add custom user creation form for roles from db
    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)

        if not form.instance.is_superuser:
            role = form.cleaned_data["role"]
            form.instance.groups.set([role])
    
    # set user roles to none superuser on creation and disable staff
    def save_model(self, request, obj, form, change):
        if not obj.is_superuser:
            role = form.cleaned_data["role"]
            
            obj.is_superuser = False
            obj.is_staff = role.name == "Administrador del Sistema"
            """
            otra version de la ultima linea
            if role.name == "Administrador del Sistema":
                obj.is_staff = True
            else:
                obj.is_staff = False
            """

        super().save_model(request, obj, form, change)