from django import forms
from django.contrib.auth.forms import AdminUserCreationForm
from django.contrib.auth.forms import UserChangeForm
from django.contrib.auth.models import Group

from .models import User


class CustomUserCreationForm(AdminUserCreationForm):
    """User creation form with a single institutional role."""

    role = forms.ModelChoiceField(
        queryset=Group.objects.all().order_by("name"),
        label="Rol institucional",
        required=True,
        empty_label="Seleccione un rol",
    )

    class Meta(AdminUserCreationForm.Meta):
        model = User
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
        )

class CustomUserChangeForm(UserChangeForm):
    """User change form with role field."""
    role = forms.ModelChoiceField(
        queryset=Group.objects.all().order_by("name"),
        label="Rol institucional",
        required=True,
        empty_label="Seleccione un rol",
    )

    class Meta(UserChangeForm.Meta):
        model = User
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance.pk:
            if self.instance.is_superuser:
                self.fields.pop("role",None)
            else:
                self.fields['role'].initial = (
                    self.instance.groups.first()
                )
