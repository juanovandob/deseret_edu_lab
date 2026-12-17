# COPILOT_CONTEXT.md
# Deseret Edu Lab — Contexto del proyecto

**Estado:** En desarrollo  
**Framework:** Django 5.2.x  
**Base de datos:** PostgreSQL  
**Entorno:** Windows 11 + WSL2 Ubuntu + VS Code  
**Aplicación actual:** accounts  
**Fase actual:** Autenticación, autorización y seguridad de Django Admin.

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
- Python.
- Entorno virtual `.venv`.
- Django 5.2.x.
- PostgreSQL.
- Docker.
- Git.

### Directorio

/home/juanca/deseret-edu-lab

### Dependencias instaladas

- Django 5.2.x
- psycopg[binary]
- python-dotenv
- dj-database-url

No asumir que otras dependencias están instaladas.

### PostgreSQL

La base de datos funciona dentro de un contenedor Docker.

Puerto publicado:

5432

La conexión desde Django está comprobada y funciona correctamente.

### Variables de entorno

Existe un archivo `.env` en la raíz.

Variables configuradas:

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

deseret-edu-lab/
├── .venv/
├── .env
├── .gitignore
├── manage.py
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
    ├── models.py
    ├── tests.py
    ├── views.py
    └── migrations/
        ├── __init__.py
        ├── 0001_initial.py
        └── ...

La estructura representa los componentes creados durante el laboratorio.

Verificar los nombres exactos de las migraciones adicionales en el repositorio.

---

## 5. Modelo de usuario

Se utiliza un modelo personalizado basado en AbstractUser.

Archivo:

accounts/models.py

Implementación acordada:

    from django.contrib.auth.models import AbstractUser
    from django.db import models


    class User(AbstractUser):
        """Custom user model for Deseret Edu Lab."""

        first_name = models.CharField(max_length=150)
        last_name = models.CharField(max_length=150)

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
4. Administrador del sistema

Los nombres deben conservar las tildes.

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

Django permite múltiples grupos por usuario.

Durante el aprendizaje se puede experimentar con esta capacidad para comprender la acumulación de permisos.

Posteriormente debe implementarse la restricción institucional de un solo grupo por cuenta.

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

### Grupo Administrador del sistema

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

- Grupo: Administrador del sistema.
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

## 9. CustomUserAdmin actual

Archivo:

accounts/admin.py

Código implementado:

    from django.contrib import admin
    from django.contrib.auth.admin import UserAdmin

    from .models import User


    @admin.register(User)
    class CustomUserAdmin(UserAdmin):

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

### Función de los métodos

#### get_queryset()

Excluye las cuentas de superusuario del listado para usuarios no superusuarios.

#### has_view_permission()

Impide consultar directamente cuentas de superusuario cuando el usuario autenticado no es superusuario.

#### has_change_permission()

Impide modificar directamente cuentas de superusuario cuando el usuario autenticado no es superusuario.

#### get_fieldsets()

Elimina campos sensibles del formulario de edición.

Campos restringidos:

- is_superuser
- is_staff
- user_permissions
- groups

### Resultado confirmado

El usuario comprobó que:

- Las cuentas de superusuario desaparecieron del listado.
- Ya no aparece la opción de asignar is_superuser.
- Ya no aparece la asignación de permisos individuales.
- Django Admin continúa funcionando.

### Advertencia

Esta implementación todavía no está preparada para producción.

Se deben revisar:

- Creación de usuarios.
- Escalada de privilegios.
- Formularios de contraseñas.
- Asignación de grupos.
- Validaciones del servidor.
- Accesos directos.
- Eliminación de cuentas.
- Administración de grupos.
- Pruebas de seguridad.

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

- Proyecto Django creado.
- Entorno virtual configurado.
- PostgreSQL conectado.
- Variables de entorno configuradas.
- .gitignore preparado.
- Aplicación accounts creada.
- Modelo User personalizado.
- Migraciones iniciales aplicadas.
- Superusuario técnico creado.
- Django Admin funcionando.
- Cuatro grupos institucionales creados.
- Permisos básicos asignados.
- Usuario admin_sistema creado.
- Herencia de permisos comprobada.
- CustomUserAdmin implementado.
- Restricciones iniciales comprobadas.

### Pendiente

- Completar seguridad de CustomUserAdmin.
- Personalizar creación de usuarios.
- Permitir asignar un único rol.
- Controlar cambios de roles.
- Revisar restablecimiento de contraseñas.
- Impedir eliminación de usuarios.
- Proteger administración de grupos.
- Implementar pruebas automatizadas.
- Evaluar automatización de permisos.

---

## 12. Próximo paso inmediato

### Estudiar el formulario de creación de usuarios

Tema:

UserAdmin.add_fieldsets

Objetivo:

Comprender cómo Django construye el formulario de creación y cómo personalizarlo sin reemplazar las funcionalidades nativas.

### Actividades

1. Examinar el formulario de creación de UserAdmin.
2. Comprender la diferencia entre fieldsets y add_fieldsets.
3. Identificar los campos disponibles para admin_sistema.
4. Estudiar los formularios utilizados por Django.
5. Analizar las validaciones existentes.
6. Determinar las restricciones necesarias.
7. Implementar una personalización mínima.
8. Comprobar el resultado.

### Comportamiento esperado

El Administrador del sistema debe poder:

- Crear cuentas ordinarias.
- Modificar sus datos.
- Activar y desactivar usuarios.
- Restablecer contraseñas.
- Asignar roles institucionales.
- Cambiar roles institucionales.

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

Estado: Pendiente.

- Múltiples grupos como experimento.
- Acumulación de permisos.
- Restricción de un grupo por cuenta.

### Etapa 6. Personalización de Django Admin

Estado: En desarrollo.

- CustomUserAdmin.
- get_queryset().
- has_view_permission().
- has_change_permission().
- get_fieldsets().
- add_fieldsets.
- Formularios.
- Validaciones.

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

La última modificación fue CustomUserAdmin en accounts/admin.py.

El usuario confirmó que las restricciones iniciales funcionan.

El siguiente ejercicio debe centrarse en:

- UserAdmin.add_fieldsets.
- Formulario de creación de usuarios.
- Diferencias entre creación y edición.
- Validaciones.
- Prevención de escalada de privilegios.

No avanzar todavía hacia nuevos módulos.

Primero completar el aprendizaje y la seguridad del sistema de cuentas.