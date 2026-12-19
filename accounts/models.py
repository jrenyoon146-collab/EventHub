from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # TODO: Make email the unique login identifier.
    # Hint: set USERNAME_FIELD and REQUIRED_FIELDS appropriately.
    email = models.EmailField(unique=True)

    # TODO: Add a custom manager if you need one for creating users/superusers.
    pass
