from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    # Additional fields can be added here if needed
    pass

    def __str__(self):
        return self.username