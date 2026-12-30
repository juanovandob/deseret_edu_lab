# COPILOT_CONTEXT.md
# Deseret Edu Lab — Contexto del proyecto

**Estado:** En desarrollo  
**Framework:** Django 5.2.20  
**Base de datos:** PostgreSQL 17 (Docker)  
**Entorno:** Windows 11 + WSL2 Ubuntu + VS Code  
**Aplicación actual:** accounts  
**Fase actual:** Autenticación, autorización, formularios de usuario y seguridad de Django Admin.

---

## 1. Propósito

Deseret Edu Lab es un proyecto Django creado desde cero para aprender a implementar las necesidades de Deseret Edu utilizando principalmente las funcionalidades nativas del framework.

El laboratorio tiene dos objetivos:

1. Aprender Django mediante ejercicios prácticos.
2. Evaluar si puede convertirse en la base del proyecto principal Deseret Edu.

No se pretende copiar automáticamente la arquitectura del proyecto original.

### Principios

- Primero utilizar las herramientas nativas de Django.
- Personalizar únicamente cuando exista una necesidad justificada.
- Evitar sobreingeniería.
- Comprender cada componente antes de implementarlo.
- Avanzar paso a paso.
- Comprobar cada cambio.
- Mantener buenas prácticas de seguridad.
- Documentar las decisiones importantes.

### Metodología de aprendizaje

El usuario es un desarrollador de nivel intermedio.

Copilot debe actuar como colaborador técnico y tutor, no como un agente que desarrolla todo automáticamente.

Para cada funcionalidad:

1. Explicar el problema.
2. Identificar qué proporciona Django.
3. Analizar las alternativas.
4. Explicar el código necesario.
5. Implementar un cambio pequeño.
6. Comprobar su funcionamiento.
7. Continuar únicamente después de la validación del usuario.

No repetir explicaciones básicas que el usuario ya domina.

---

## 2. Contexto institucional

Deseret Edu es un sistema de gestión escolar para una institución específica de Guatemala.

Características:

- Menos de 100 estudiantes.
- Primaria: primero a sexto.
- Ciclo básico: primero a tercero.
- Preprimaria prevista para el futuro.
- Ciclo escolar anual de enero a octubre.
- Currículo Nacional Base de Guatemala (CNB), con adaptaciones institucionales.
- Moneda: quetzales (GTQ).
- Idioma: español.
- Zona horaria: America/Guatemala.

No es un SaaS ni un sistema multi-tenant.

### Objetivo del sistema principal

Centralizar la gestión de:

- Usuarios y permisos.
- Estructura académica.
- Estudiantes y encargados.
- Inscripciones y matrículas.
- Cobros y pagos.
- Caja.
- Asistencia.
- Calificaciones.
- Boletas.
- Promoción.
- Historial académico.

### Prioridad institucional

El plan de desarrollo del proyecto principal establece como primera salida los módulos de inscripciones y cobros.

Fecha objetivo documentada:

4 de enero de 2027.

Margen de estabilización:

5 al 8 de enero de 2027.

Esta fecha corresponde al proyecto principal y no implica que el laboratorio tenga automáticamente el mismo calendario.

---

## 3. Entorno de desarrollo

El laboratorio utiliza:

- Windows 11.
- WSL2 con Ubuntu.
- VS Code conectado a WSL.
- Python (desarrollado con Python 3.14.4; requisito 3.12+).
- Entorno virtual `.venv`.
- Django 5.2.20.
- PostgreSQL 17.
- Docker y Docker Compose (`postgres-django-LAB/docker-compose.yml`).
- Git.

### Directorio

/home/juanca/deseret_edu_lab

### Dependencias instaladas (`requirements.txt`)

- Django==5.2.20
- psycopg==3.3.10
- psycopg-binary==3.3.10
- python-dotenv==1.2.4
- dj-database-url==3.1.2
- asgiref==3.13.0
- sqlparse==0.6.1

No asumir que otras dependencias están instaladas.

### PostgreSQL

La base de datos funciona dentro de un contenedor Docker definido en `postgres-django-LAB/docker-compose.yml` con su propio archivo `postgres-django-LAB/.env` (a partir de `postgres-django-LAB/.env.example`).

Puerto publicado por defecto:

5432

La conexión desde Django está comprobada y funciona correctamente.

### Variables de entorno

Existe un archivo `.env` en la raíz (a partir de `.env.example`) y otro en `postgres-django-LAB/.env`.

Variables configuradas en la raíz:

- SECRET_KEY
- DEBUG
- ALLOWED_HOSTS
- DATABASE_URL

Django utiliza `python-dotenv` y `dj-database-url`.

No compartir ni versionar credenciales.

### Configuración regional

LANGUAGE_CODE = "es"
TIME_ZONE = "America/Guatemala"
USE_I18N = True
USE_TZ = True

### Git

Existe `.gitignore`.

Se excluyen:

- .venv/
- .env
- Archivos temporales.
- Cachés de Python.
- Archivos locales de IDE.
- Logs.

Las migraciones deben versionarse.

---

## 4. Estructura actual

deseret_edu_lab/
├── .venv/
├── .env
├── .env.example
├── .gitignore
├── README.md
├── copilot_context.md
├── manage.py
├── requirements.txt
├── postgres-django-LAB/
│   ├── .env
│   ├── .env.example
│   └── docker-compose.yml
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── accounts/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── urls.py
    ├── views.py
    ├── templates/
    │   └── accounts/
    │       ├── home.html
    │       ├── login.html
    │       ├── password_change.html
    │       └── password_change_done.html
    ├── tests/
    │   ├── __init__.py
    │   └── test_admin.py
    └── migrations/
        ├── __init__.py
        ├── 0001_initial.py
        ├── 0002_alter_user_first_name_alter_user_last_name.py
        └── 0003_alter_user_first_name_alter_user_last_name.py

La estructura representa los componentes creados durante el laboratorio.

Verificar los nombres exactos de las migraciones adicionales en el repositorio.

---

## 5. Modelo de usuario

Se utiliza un modelo personalizado basado en AbstractUser.

Archivo:

accounts/models.py

Implementación acordada:

    from django.db import models
    from django.contrib.auth.models import AbstractUser


    class User(AbstractUser):
        first_name = models.CharField(
            verbose_name='Nombres',
            max_length=150,
        )
        last_name = models.CharField(
            verbose_name='Apellidos',
            max_length=150,
        )

        REQUIRED_FIELDS = ["first_name", "last_name"]

Configuración:

AUTH_USER_MODEL = "accounts.User"

### Decisiones

- Mantener username como identificador.
- Exigir nombre y apellido.
- Aprovechar la autenticación heredada.
- Utilizar grupos y permisos nativos.
- No crear un modelo Role.
- No añadir inicialmente roles.py, services.py ni setup_roles.py.

### Conceptos estudiados

- User.
- AbstractUser.
- AbstractBaseUser.
- Herencia.
- REQUIRED_FIELDS.
- AUTH_USER_MODEL.
- ORM.
- Migraciones.

Las migraciones iniciales están aplicadas sobre PostgreSQL.

---

## 6. Grupos institucionales

Se crearon cuatro grupos desde Django Admin:

1. Dirección
2. Administración
3. Docente
4. Administrador del Sistema

Los nombres deben conservar las tildes y mayúsculas exactas (`CustomUserAdmin.save_model` compara exactamente contra `"Administrador del Sistema"` para otorgar `is_staff=True`).

Se utiliza:

django.contrib.auth.models.Group

### Regla institucional DEC-021

Cada cuenta debe tener exactamente un rol institucional.

- Un rol corresponde a un grupo.
- No se permiten combinaciones.
- Si una persona desempeña dos funciones, utiliza dos cuentas.
- Dirección tiene todos los permisos de Administración más los exclusivos.
- El Administrador del sistema es independiente.
- El superusuario técnico puede permanecer sin rol.

### Diferencia del laboratorio

Django permite múltiples grupos por usuario a nivel de modelo (`ManyToManyField`).

En `CustomUserAdmin` (`accounts/admin.py`) y `accounts/forms.py` ya se implementó la restricción de un único rol institucional por usuario al crear y editar cuentas no superusuario (`form.instance.groups.set([role])`).

No es obligatorio utilizar setup_roles en el laboratorio.

Los grupos y permisos pueden configurarse inicialmente desde Django Admin.

---

## 7. Permisos estudiados

Django genera cuatro permisos predeterminados por modelo:

- add
- change
- delete
- view

Para accounts.User:

- accounts.add_user
- accounts.change_user
- accounts.delete_user
- accounts.view_user

Se comprobó que Django permite asignar permisos a grupos y que los usuarios los heredan.

### Grupo Administrador del Sistema

Permisos asignados:

- accounts.add_user
- accounts.change_user
- accounts.view_user

Permiso no asignado:

- accounts.delete_user

### Usuario de pruebas

Nombre:

admin_sistema

IMPORTANTE: No utilizar test_admin en ejemplos posteriores.

Configuración:

- Grupo: Administrador del Sistema.
- is_staff = True.
- is_superuser = False.

### Resultados comprobados

    user.has_perm("accounts.add_user")     # True
    user.has_perm("accounts.change_user")  # True
    user.has_perm("accounts.view_user")    # True
    user.has_perm("accounts.delete_user")  # False

    user.is_staff       # True
    user.is_superuser   # False

Todas las comprobaciones funcionaron.

---

## 8. Descubrimiento de seguridad

Durante las pruebas se identificó una limitación importante de UserAdmin.

El usuario admin_sistema podía:

- Modificar el atributo is_superuser.
- Convertir otras cuentas en superusuarios.
- Modificar permisos individuales.
- Conceder privilegios elevados.

### Causa

El permiso accounts.change_user autoriza modificar usuarios, pero no establece automáticamente restricciones por campo.

### Decisión

Extender UserAdmin en lugar de reemplazarlo.

El objetivo es aprovechar las funcionalidades nativas y personalizar únicamente las restricciones institucionales.

---

## 9. Formularios y CustomUserAdmin actual

### Formularios (`accounts/forms.py`)

Se implementaron dos formularios para gestionar un único rol institucional (`Group`) obligatorio:

- `CustomUserCreationForm(AdminUserCreationForm)`: añade el campo `role` (`ModelChoiceField` sobre `Group.objects.all().order_by("name")`) junto a `username`, `first_name`, `last_name` y `email`.
- `CustomUserChangeForm(UserChangeForm)`: añade el campo `role`; en `__init__`, si `self.instance.is_superuser` elimina el campo `role`, y para el resto lo inicializa con `self.instance.groups.first()`.

### Admin (`accounts/admin.py`)

`CustomUserAdmin(UserAdmin)` registrado para `User` incluye:

- `add_form = CustomUserCreationForm`, `form = CustomUserChangeForm` y `add_fieldsets` personalizado con `role`.
- `get_queryset()`: excluye cuentas `is_superuser=True` para usuarios no superusuarios.
- `has_view_permission()` y `has_change_permission()`: impiden ver o editar cuentas de superusuario cuando `request.user` no es superusuario.
- `get_fieldsets()`:
  - Para superusuarios editando a un no superusuario (`obj is not None and not obj.is_superuser`), agrega el fieldset `"Rol institucional"` con `role`.
  - Para no superusuarios, oculta `is_superuser`, `is_staff`, `user_permissions` y `groups`, y agrega `"Rol institucional"` cuando `obj is not None`.
- `get_readonly_fields()`: marca `is_active` como solo lectura cuando un usuario no superusuario se edita a sí mismo (`obj.pk == request.user.pk`).
- `get_form()`: cuando un no superusuario se edita a sí mismo, subclasea el formulario (`SelfEditForm`) y deshabilita `role` (`disabled = True`) para impedir que cambie su propio rol.
- `save_model()`: para cuentas no superusuario, fuerza `obj.is_superuser = False` y asigna `obj.is_staff = role.name == "Administrador del Sistema"`.
- `save_related()`: para cuentas no superusuario, sincroniza el grupo único con `form.instance.groups.set([role])`.

### Resultado confirmado

- Las cuentas de superusuario no aparecen ni son accesibles para usuarios no superusuarios.
- En creación y edición se asigna un único rol institucional mediante `role`.
- El `Administrador del Sistema` obtiene `is_staff=True` automáticamente al guardar, sin poder escalar privilegios ni alterar su propio `role` o `is_active`.
- Los superusuarios también pueden ver y asignar el fieldset `Rol institucional` al editar cuentas no superusuario.

### Advertencia

Esta implementación todavía requiere completar controles antes de producción:

- Revisar `has_delete_permission()` (impedir eliminación de cuentas / superusuarios).
- Proteger la administración de grupos (`GroupAdmin`).
- Revisar restablecimiento/cambio de contraseñas y accesos directos.
- Implementar pruebas automatizadas en `accounts/tests.py`.

Ocultar controles no equivale a garantizar una autorización completa.

---

## 10. Conceptos de Python estudiados

Durante la personalización se explicaron:

- Herencia.
- Sobrescritura de métodos.
- super().
- self.
- request.
- request.user.
- Parámetros opcionales.
- None.
- Operador and.
- QuerySet.
- filter().
- Tuplas.
- Conjuntos.
- Diccionarios.
- Desempaquetado.
- Comprensiones de generadores.
- Expansión de diccionarios con **.
- Construcción dinámica de fieldsets.

Cuando el código sea complejo, explicar también una versión equivalente con bucles tradicionales.

Priorizar claridad y mantenibilidad.

---

## 11. Estado del laboratorio

### Completado

- Proyecto Django creado y documentado (`README.md`, `requirements.txt`, `.env.example`).
- Entorno virtual y Docker Compose para PostgreSQL 17 configurados (`postgres-django-LAB/`).
- Variables de entorno configuradas.
- .gitignore preparado.
- Aplicación `accounts` creada.
- Modelo `User` personalizado con `verbose_name` en español (`Nombres`, `Apellidos`) y 3 migraciones aplicadas.
- Superusuario técnico creado.
- Django Admin funcionando.
- Cuatro grupos institucionales definidos.
- `CustomUserCreationForm` y `CustomUserChangeForm` implementados en `accounts/forms.py`.
- `CustomUserAdmin` implementado con `add_fieldsets`, restricción de superusuarios, asignación/cambio de rol único (`groups.set([role])`), asignación automática de `is_staff` para `Administrador del Sistema`, protección de auto-edición (`is_active` readonly y `role` disabled) y visibilidad de `Rol institucional` para superusuarios.
- Suite de pruebas de seguridad en `accounts/tests/test_admin.py` (40 pruebas: aislamiento de superusuarios, creación/edición `POST`, auto-edición, restricción de eliminación, formularios inválidos y cambio de contraseñas en Django Admin).
- Vistas y templates básicos de autenticación en `accounts/urls.py`, `accounts/views.py` y `accounts/templates/accounts/` (`login`, `home` con `@login_required`, `logout` por POST, `password_change` con `reverse_lazy("password_change_done")` y `password_change_done`), junto con `LOGIN_URL` y `LOGIN_REDIRECT_URL` en `config/settings.py`.

### Pendiente

- Definir `LOGIN_REDIRECT_URL` definitivo (`home` en lugar de `/admin/` cuando corresponda).
- Proteger administración de grupos (`GroupAdmin`).
- Añadir pruebas automatizadas para las vistas de autenticación en `accounts/urls.py`.
- Evaluar automatización de permisos.

---

## 12. Próximo paso inmediato

### Pruebas de vistas de autenticación y protección de `GroupAdmin`

Tema:

Pruebas para las vistas de `accounts/urls.py` (`login`, `home`, `logout`, `password_change`) y cierre de `GroupAdmin`.

Objetivo:

Verificar el flujo de autenticación fuera de Django Admin y proteger la administración de grupos.

### Actividades

1. Ajustar `LOGIN_REDIRECT_URL` cuando se pruebe el flujo completo para usuarios no `is_staff`.
2. Añadir pruebas para `login`, `home`, `logout` y `password_change` en `accounts/tests/`.
3. Analizar cómo proteger `GroupAdmin` para que no se puedan alterar roles o permisos desde Admin sin autorización.
4. Comprobar todas las pruebas ejecutando `python manage.py test`.

### Comportamiento esperado

El Administrador del Sistema debe poder:

- Crear cuentas ordinarias.
- Modificar sus datos.
- Activar y desactivar usuarios (excepto su propia cuenta).
- Restablecer contraseñas.
- Asignar roles institucionales.
- Cambiar roles institucionales (excepto el suyo).

No debe poder:

- Convertirse en superusuario.
- Crear superusuarios.
- Modificar superusuarios técnicos.
- Conceder permisos arbitrarios.
- Eliminar cuentas.
- Acceder a información académica o financiera sin autorización.

---

## 13. Plan de aprendizaje

### Etapa 1. Crear el proyecto

Estado: Completada.

- Django.
- Aplicaciones.
- PostgreSQL.
- Configuración.
- Migraciones.
- Django Admin.

### Etapa 2. Modelo de usuario

Estado: Completada inicialmente.

- User.
- AbstractUser.
- AbstractBaseUser.
- REQUIRED_FIELDS.
- AUTH_USER_MODEL.

### Etapa 3. Grupos

Estado: Completada inicialmente.

- Group.
- Creación de grupos.
- Asignación de usuarios.

### Etapa 4. Permisos

Estado: En desarrollo.

- Permisos automáticos.
- Permisos de grupo.
- has_perm().
- is_staff.
- is_superuser.
- Restricciones administrativas.

### Etapa 5. Relaciones entre grupos

Estado: Completada inicialmente.

- Restricción de un grupo por cuenta implementada en `CustomUserCreationForm`, `CustomUserChangeForm` y `CustomUserAdmin.save_related()`.

### Etapa 6. Personalización de Django Admin

Estado: En desarrollo (avanzada).

- CustomUserAdmin (`get_queryset`, `has_view_permission`, `has_change_permission`, `get_fieldsets`, `add_fieldsets`, `get_readonly_fields`, `get_form`, `save_model`, `save_related`).
- Formularios (`CustomUserCreationForm`, `CustomUserChangeForm`).
- Pendiente: `has_delete_permission`, protección de `GroupAdmin` y revisión de contraseñas.

### Etapa 7. Permisos institucionales

Estado: Pendiente.

- Permisos personalizados.
- Permisos por capacidad.
- Dirección y Administración.
- Administración técnica.
- Protección de vistas.

### Etapa 8. Automatización y pruebas

Estado: Pendiente.

- Pruebas de modelos.
- Pruebas de permisos.
- Pruebas de Django Admin.
- Pruebas de seguridad.
- Automatización justificada de grupos y permisos.

---

## 14. Evolución posterior

Si el laboratorio funciona satisfactoriamente, podrá evaluarse como base del proyecto principal.

Aplicaciones candidatas:

- accounts
- academic
- students
- enrollments
- billing
- core

No crearlas automáticamente.

Cada aplicación debe introducirse cuando corresponda a una necesidad funcional concreta.

### Arquitectura

El proyecto principal contempla un monolito modular.

La propuesta DEC-020 considera:

- Django Templates.
- HTMX.
- Bootstrap 5.
- PostgreSQL.
- PWA mínima.

Esta propuesta está pendiente de confirmación explícita.

El laboratorio no debe asumirla como una decisión definitiva.

---

## 15. Documentación de referencia

### Contexto general

- AI_CONTEXT.md

### Decisiones

- decision-log.md
- DEC-021: un rol por cuenta.

### Roles y permisos

- 03-actors-and-permissions.md

### Planificación

- 07-development-plan.md
- master-roadmap.md
- project-status.md

### Reglas académicas

- 01-academic-structure.md
- 02-student-lifecycle-and-academic-rules.md

### Estudiantes e inscripciones

- 05-student-records-and-enrollment.md
- 06-enrollment-and-billing-rules.md

### Caja

- 04-cash-requeriments.md.md

### Producto

- vision.md
- mvp-definition.md
- problem-discovery.md
- wishlist.md

Consultar los documentos relevantes antes de implementar reglas institucionales.

Distinguir siempre entre decisiones aprobadas y propuestas pendientes.

---

## 16. Instrucciones para Copilot

Al continuar el proyecto:

1. Leer COPILOT_CONTEXT.md.
2. Identificar la etapa actual.
3. Revisar el código existente.
4. Consultar la documentación institucional pertinente.
5. No asumir que el laboratorio es idéntico al proyecto principal.
6. Priorizar Django nativo.
7. Evitar abstracciones innecesarias.
8. Explicar antes de implementar.
9. Avanzar mediante cambios pequeños.
10. Comprobar cada modificación.
11. No generar migraciones innecesarias.
12. No modificar decisiones institucionales sin autorización.
13. Priorizar seguridad y validación del servidor.
14. Incorporar pruebas para reglas sensibles.
15. Mantener código y nombres técnicos en inglés.
16. Explicar en español.
17. Respetar el ritmo de aprendizaje del usuario.

### Principio fundamental

El objetivo no es que Copilot programe todo.

El objetivo es que el desarrollador comprenda Django, domine sus herramientas y decida qué personalizaciones necesita realmente su aplicación.

---

## 17. Punto exacto de continuación

Se completaron las 40 pruebas de `CustomUserAdmin` en `accounts/tests/test_admin.py` (incluyendo eliminación y cambio de contraseñas) y se añadieron las vistas básicas de autenticación (`login`, `home`, `logout`, `password_change` con `reverse_lazy`) en `accounts/urls.py`.

El siguiente ejercicio debe centrarse en:

- Probar el flujo de `login` → `home` → `password_change` (ajustando `LOGIN_REDIRECT_URL` cuando corresponda) y cubrirlo con pruebas automatizadas.
- Proteger `GroupAdmin` en `accounts/admin.py`.

No avanzar todavía hacia nuevos módulos.

Primero completar la seguridad y las pruebas del sistema de cuentas.