from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class AccountType(models.TextChoices):
        WORKSPACE = 'workspace', 'Workspace'
        LIGHT = 'light', 'Light'

    account_type = models.CharField(
        max_length=20,
        choices=AccountType.choices,
        default=AccountType.LIGHT,
    )