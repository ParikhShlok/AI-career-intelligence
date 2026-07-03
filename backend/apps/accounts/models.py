from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Application user with room for career-specific profile fields."""

    email = models.EmailField(unique=True)
    headline = models.CharField(max_length=160, blank=True)
    target_role = models.CharField(max_length=120, blank=True)

    REQUIRED_FIELDS = ["email"]

    def __str__(self):
        return self.username

