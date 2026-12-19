from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    anilist_id = models.PositiveIntegerField(unique=True, null=True, blank=True)

