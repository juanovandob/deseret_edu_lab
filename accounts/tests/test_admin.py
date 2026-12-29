from django.contrib import admin
from django.contrib.auth.models import Group, Permission
from django.test import RequestFactory, TestCase
from django.urls import reverse

from accounts.admin import CustomUserAdmin
from accounts.models import User


class UserAdminSecurityTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.system_group = Group.objects.create(
            name="Administrador del Sistema"
        )
        cls.teacher_group = Group.objects.create(
            name="Docente"
        )
        cls.direction_group = Group.objects.create(
            name="Dirección"
        )

        cls.superuser = User.objects.create_superuser(
            username="superuser_test",
            password="TestPassword123!",
            first_name="Super",
            last_name="Usuario",
        )

        cls.admin_user = User.objects.create_user(
            username="admin_sistema",
            password="TestPassword123!",
            first_name="Admin",
            last_name="Sistema",
            is_staff=True,
        )
        cls.admin_user.groups.add(cls.system_group)

        cls.teacher = User.objects.create_user(
            username="docente_test",
            password="TestPassword123!",
            first_name="Juan",
            last_name="Docente",
        )
        cls.teacher.groups.add(cls.teacher_group)

        cls.direction_user = User.objects.create_user(
            username="direccion_test",
            password="TestPassword123!",
            first_name="Ana",
            last_name="Dirección",
        )
        cls.direction_user.groups.add(cls.direction_group)

        for codename in (
            "add_user",
            "change_user",
            "view_user",
        ):
            permission = Permission.objects.get(
                codename=codename,
                content_type__app_label="accounts",
            )
            cls.system_group.permissions.add(permission)

    def setUp(self):
        self.factory = RequestFactory()
        self.user_admin = CustomUserAdmin(User, admin.site)
        self.client.force_login(self.admin_user)

    def make_request(self, user=None):
        request = self.factory.get("/admin/accounts/user/")
        request.user = user or self.admin_user
        return request

    def add_url(self):
        return reverse("admin:accounts_user_add")

    def changelist_url(self):
        return reverse("admin:accounts_user_changelist")

    def change_url(self, user):
        return reverse(
            "admin:accounts_user_change",
            args=[user.pk],
        )

    def delete_url(self, user):
        return reverse(
            "admin:accounts_user_delete",
            args=[user.pk],
        )

    # --------------------------------------------------
    # Queryset and visibility
    # --------------------------------------------------

    def test_admin_queryset_excludes_superusers(self):
        request = self.make_request()

        queryset = self.user_admin.get_queryset(request)

        self.assertNotIn(self.superuser, queryset)
        self.assertIn(self.teacher, queryset)
        self.assertIn(self.admin_user, queryset)

    def test_superuser_queryset_includes_superusers(self):
        request = self.make_request(self.superuser)

        queryset = self.user_admin.get_queryset(request)

        self.assertIn(self.superuser, queryset)
        self.assertIn(self.teacher, queryset)

    # --------------------------------------------------
    # Object permissions
    # --------------------------------------------------

    def test_admin_cannot_view_superuser(self):
        request = self.make_request()

        allowed = self.user_admin.has_view_permission(
            request,
            self.superuser,
        )

        self.assertFalse(allowed)

    def test_admin_cannot_change_superuser(self):
        request = self.make_request()

        allowed = self.user_admin.has_change_permission(
            request,
            self.superuser,
        )

        self.assertFalse(allowed)

    def test_admin_can_change_regular_user(self):
        request = self.make_request()

        allowed = self.user_admin.has_change_permission(
            request,
            self.teacher,
        )

        self.assertTrue(allowed)

    def test_superuser_can_change_superuser(self):
        request = self.make_request(self.superuser)

        allowed = self.user_admin.has_change_permission(
            request,
            self.superuser,
        )

        self.assertTrue(allowed)

    def test_admin_cannot_access_superuser_change_url(self):
        response = self.client.get(
            self.change_url(self.superuser)
        )

        self.assertRedirects(response, reverse("admin:index"))

    def test_admin_cannot_post_to_superuser_change_url(self):
        response = self.client.post(
            self.change_url(self.superuser),
            {
                "username": "modified_superuser",
                "first_name": "Modified",
                "last_name": "User",
            },
        )

        self.assertRedirects(response, reverse("admin:index"))

        self.superuser.refresh_from_db()

        self.assertEqual(
            self.superuser.username,
            "superuser_test",
        )

    # --------------------------------------------------
    # Fieldsets
    # --------------------------------------------------

    def test_admin_fieldsets_hide_sensitive_fields(self):
        request = self.make_request()

        fieldsets = self.user_admin.get_fieldsets(
            request,
            self.teacher,
        )

        fields = {
            field
            for _, options in fieldsets
            for field in options["fields"]
        }

        restricted_fields = {
            "is_superuser",
            "is_staff",
            "user_permissions",
            "groups",
        }

        self.assertTrue(
            restricted_fields.isdisjoint(fields)
        )

        self.assertIn("role", fields)

    def test_superuser_fieldsets_include_sensitive_fields(self):
        request = self.make_request(self.superuser)

        fieldsets = self.user_admin.get_fieldsets(
            request,
            self.teacher,
        )

        fields = {
            field
            for _, options in fieldsets
            for field in options["fields"]
        }

        self.assertIn("is_superuser", fields)
        self.assertIn("is_staff", fields)
        self.assertIn("groups", fields)
        self.assertIn("user_permissions", fields)
        self.assertIn("role", fields)

    def test_superuser_edit_form_does_not_duplicate_role(self):
        request = self.make_request(self.superuser)

        fieldsets = self.user_admin.get_fieldsets(
            request,
            self.superuser,
        )

        fields = [
            field
            for _, options in fieldsets
            for field in options["fields"]
        ]

        self.assertNotIn("role", fields)

    # --------------------------------------------------
    # Readonly fields
    # --------------------------------------------------

    def test_admin_cannot_deactivate_himself(self):
        request = self.make_request()

        readonly_fields = self.user_admin.get_readonly_fields(
            request,
            self.admin_user,
        )

        self.assertIn("is_active", readonly_fields)

    def test_admin_can_edit_other_user_active_status(self):
        request = self.make_request()

        readonly_fields = self.user_admin.get_readonly_fields(
            request,
            self.teacher,
        )

        self.assertNotIn("is_active", readonly_fields)

    # --------------------------------------------------
    # Role field protection
    # --------------------------------------------------

    def test_admin_cannot_change_own_role(self):
        request = self.make_request()

        form_class = self.user_admin.get_form(
            request,
            self.admin_user,
        )

        form = form_class(instance=self.admin_user)

        self.assertIn("role", form.fields)
        self.assertTrue(form.fields["role"].disabled)

    def test_admin_can_change_other_user_role(self):
        request = self.make_request()

        form_class = self.user_admin.get_form(
            request,
            self.teacher,
        )

        form = form_class(instance=self.teacher)

        self.assertIn("role", form.fields)
        self.assertFalse(form.fields["role"].disabled)

    def test_role_field_does_not_remain_disabled(self):
        request = self.make_request()

        own_form_class = self.user_admin.get_form(
            request,
            self.admin_user,
        )
        own_form = own_form_class(
            instance=self.admin_user
        )

        other_form_class = self.user_admin.get_form(
            request,
            self.teacher,
        )
        other_form = other_form_class(
            instance=self.teacher
        )

        self.assertTrue(
            own_form.fields["role"].disabled
        )

        self.assertFalse(
            other_form.fields["role"].disabled
        )

    def test_superuser_role_field_is_not_disabled(self):
        request = self.make_request(self.superuser)

        form_class = self.user_admin.get_form(
            request,
            self.teacher,
        )

        form = form_class(instance=self.teacher)

        self.assertFalse(form.fields["role"].disabled)

    # --------------------------------------------------
    # Role assignment and staff status (POST flows)
    # --------------------------------------------------

    def test_create_system_admin_assigns_single_group_and_staff(self):
        response = self.client.post(
            self.add_url(),
            {
                "username": "nuevo_admin",
                "first_name": "Nuevo",
                "last_name": "Admin",
                "email": "nuevo@deseret.edu.gt",
                "role": self.system_group.pk,
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
                "is_superuser": "on",
            },
        )

        created = User.objects.get(username="nuevo_admin")
        self.assertRedirects(response, self.change_url(created))
        self.assertIsNone(response.context)
        self.assertEqual(list(created.groups.all()), [self.system_group])
        self.assertTrue(created.is_staff)
        self.assertFalse(created.is_superuser)

    def test_create_teacher_keeps_staff_and_superuser_false(self):
        response = self.client.post(
            self.add_url(),
            {
                "username": "nuevo_docente",
                "first_name": "Carlos",
                "last_name": "Pérez",
                "email": "carlos@deseret.edu.gt",
                "role": self.teacher_group.pk,
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
                "is_staff": "on",
                "is_superuser": "on",
            },
        )

        created = User.objects.get(username="nuevo_docente")
        self.assertRedirects(response, self.change_url(created))
        self.assertIsNone(response.context)
        self.assertEqual(list(created.groups.all()), [self.teacher_group])
        self.assertFalse(created.is_staff)
        self.assertFalse(created.is_superuser)

    def test_changing_role_replaces_group_and_updates_staff_status(self):
        target = User.objects.create_user(
            username="temp_admin",
            password="TestPassword123!",
            first_name="Temp",
            last_name="Admin",
            is_staff=True,
        )
        target.groups.add(self.system_group)

        response = self.client.post(
            self.change_url(target),
            {
                "username": target.username,
                "first_name": target.first_name,
                "last_name": target.last_name,
                "email": target.email,
                "role": self.teacher_group.pk,
                "is_active": "on",
                "date_joined_0": target.date_joined.strftime("%Y-%m-%d"),
                "date_joined_1": target.date_joined.strftime("%H:%M:%S"),
            },
        )

        self.assertRedirects(response, self.changelist_url())
        self.assertIsNone(response.context)

        target.refresh_from_db()
        self.assertEqual(list(target.groups.all()), [self.teacher_group])
        self.assertFalse(target.is_staff)
        self.assertFalse(target.is_superuser)

    def test_admin_self_edit_post_cannot_change_role_or_deactivate(self):
        response = self.client.post(
            self.change_url(self.admin_user),
            {
                "username": self.admin_user.username,
                "first_name": "Admin Editado",
                "last_name": self.admin_user.last_name,
                "email": self.admin_user.email,
                "role": self.teacher_group.pk,
                "date_joined_0": self.admin_user.date_joined.strftime("%Y-%m-%d"),
                "date_joined_1": self.admin_user.date_joined.strftime("%H:%M:%S"),
            },
        )

        self.assertRedirects(response, self.changelist_url())
        self.assertIsNone(response.context)

        self.admin_user.refresh_from_db()
        self.assertEqual(self.admin_user.first_name, "Admin Editado")
        self.assertTrue(self.admin_user.is_active)
        self.assertTrue(self.admin_user.is_staff)
        self.assertEqual(list(self.admin_user.groups.all()), [self.system_group])

    # --------------------------------------------------
    # Unauthorized users
    # --------------------------------------------------

    def test_regular_user_cannot_access_admin(self):
        self.client.force_login(self.teacher)

        response = self.client.get(
            reverse("admin:index")
        )

        self.assertRedirects(
            response,
            f"{reverse('admin:login')}?next={reverse('admin:index')}",
        )

    def test_regular_user_cannot_edit_users(self):
        self.client.force_login(self.teacher)

        response = self.client.get(
            self.change_url(self.admin_user)
        )

        self.assertRedirects(
            response,
            f"{reverse('admin:login')}?next={self.change_url(self.admin_user)}",
        )

    # --------------------------------------------------
    # User deletion
    # --------------------------------------------------

    def test_admin_does_not_have_delete_permission(self):
        request = self.make_request()

        self.assertFalse(
            self.user_admin.has_delete_permission(request, self.teacher)
        )
        self.assertFalse(
            self.user_admin.has_delete_permission(request, self.superuser)
        )

    def test_superuser_has_delete_permission_for_regular_user(self):
        request = self.make_request(self.superuser)

        self.assertTrue(
            self.user_admin.has_delete_permission(request, self.teacher)
        )

    def test_admin_cannot_delete_user_via_post(self):
        response = self.client.post(
            self.delete_url(self.teacher),
            {"post": "yes"},
        )

        self.assertEqual(response.status_code, 403)
        self.assertTrue(User.objects.filter(pk=self.teacher.pk).exists())

    def test_admin_cannot_delete_superuser_via_post(self):
        response = self.client.post(
            self.delete_url(self.superuser),
            {"post": "yes"},
        )

        self.assertEqual(response.status_code, 403)
        self.assertTrue(User.objects.filter(pk=self.superuser.pk).exists())

    # --------------------------------------------------
    # Invalid forms
    # --------------------------------------------------

    def test_create_user_without_role_is_invalid(self):
        response = self.client.post(
            self.add_url(),
            {
                "username": "sin_rol",
                "first_name": "Sin",
                "last_name": "Rol",
                "email": "sinrol@deseret.edu.gt",
                "role": "",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="sin_rol").exists())

    def test_create_user_with_mismatched_passwords_is_invalid(self):
        response = self.client.post(
            self.add_url(),
            {
                "username": "clave_distinta",
                "first_name": "Clave",
                "last_name": "Distinta",
                "email": "clave@deseret.edu.gt",
                "role": self.teacher_group.pk,
                "password1": "StrongPass123!",
                "password2": "OtraClave456!",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="clave_distinta").exists())

    def test_create_user_without_required_name_is_invalid(self):
        response = self.client.post(
            self.add_url(),
            {
                "username": "sin_nombre",
                "first_name": "",
                "last_name": "",
                "email": "sinnombre@deseret.edu.gt",
                "role": self.teacher_group.pk,
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="sin_nombre").exists())

    def test_change_user_without_role_is_invalid(self):
        response = self.client.post(
            self.change_url(self.teacher),
            {
                "username": self.teacher.username,
                "first_name": "Nombre No Guardado",
                "last_name": self.teacher.last_name,
                "email": self.teacher.email,
                "role": "",
                "is_active": "on",
                "date_joined_0": self.teacher.date_joined.strftime("%Y-%m-%d"),
                "date_joined_1": self.teacher.date_joined.strftime("%H:%M:%S"),
            },
        )

        self.assertEqual(response.status_code, 200)
        self.teacher.refresh_from_db()
        self.assertEqual(self.teacher.first_name, "Juan")
        self.assertEqual(list(self.teacher.groups.all()), [self.teacher_group])