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

    
    
