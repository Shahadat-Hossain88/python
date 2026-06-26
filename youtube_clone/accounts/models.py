from django.db import models

# Create your models here.

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    profile_picture = models.URLField(
        blank=True,
        null=True
    )



    country = models.CharField(
        max_length=100,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )
    email = models.CharField(

    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.username