# Deseret Edu Lab

Proyecto Django (`Django 5.2.20`) con modelo de usuario personalizado (`accounts.User`), gestión de roles institucionales mediante grupos en el panel de administración y base de datos PostgreSQL.

## Requisitos previos

- **Python 3.12+** (desarrollado con Python 3.14.4)
- **Git**
- **Docker** y **Docker Compose** (para levantar PostgreSQL localmente)

---

## Cómo replicar el proyecto en otra PC

### 1. Clonar el repositorio

```bash
git clone https://github.com/juanovandob/deseret_edu_lab.git
cd deseret_edu_lab
```

### 2. Levantar la base de datos PostgreSQL (Docker)

El servicio de PostgreSQL está definido en `postgres-django-LAB/docker-compose.yml`.

1. Crea el archivo `.env` dentro de `postgres-django-LAB/` a partir de su plantilla:

```bash
cp postgres-django-LAB/.env.example postgres-django-LAB/.env
```

2. Edita `postgres-django-LAB/.env` y define los valores deseados (por ejemplo, `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_PORT`).
3. Inicia el contenedor:

```bash
cd postgres-django-LAB
docker compose up -d
cd ..
```

Puedes verificar que esté saludable con:

```bash
docker compose -f postgres-django-LAB/docker-compose.yml ps
```

### 3. Crear el entorno virtual e instalar dependencias

En Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

En Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configurar variables de entorno de Django

1. Crea el archivo `.env` en la raíz del proyecto a partir de `.env.example`:

```bash
cp .env.example .env
```

2. Edita `.env` y asegúrate de configurar:
   - `SECRET_KEY`: una clave secreta de Django (puedes generar una con `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`).
   - `DATABASE_URL`: debe coincidir con las credenciales y puerto definidos en `postgres-django-LAB/.env`:
     ```env
     DATABASE_URL=postgresql://<POSTGRES_USER>:<POSTGRES_PASSWORD>@localhost:<POSTGRES_PORT>/<POSTGRES_DB>
     ```

### 5. Aplicar migraciones y crear superusuario

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 6. Crear los grupos de roles institucionales

El panel de administración (`accounts.admin.CustomUserAdmin`) asigna un rol institucional a cada usuario no superusuario usando `django.contrib.auth.models.Group`. Tras iniciar el servidor, ingresa a `/admin/` con el superusuario y crea los grupos necesarios (por ejemplo: `Administrador del Sistema`, `Dirección`, `Administración`, `Docente`), o créalos por consola:

```bash
python manage.py shell -c "
from django.contrib.auth.models import Group
for name in ['Administrador del Sistema', 'Dirección', 'Administración', 'Docente']:
    Group.objects.get_or_create(name=name)
"
```

> Nota: El rol `Administrador del Sistema` otorga `is_staff=True` automáticamente al guardar el usuario desde el admin.

### 7. Ejecutar el servidor de desarrollo

```bash
python manage.py runserver
```

La aplicación quedará disponible en `http://127.0.0.1:8000/` y el panel de administración en `http://127.0.0.1:8000/admin/`.
