from django import forms
from django.contrib.auth.forms import AdminUserCreationForm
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