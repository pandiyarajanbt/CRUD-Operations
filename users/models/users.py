from django.db import models
from django.contrib.auth.models import AbstractUser
from users.models.user_manager import UserManager
from enum import Enum
from lib.choices import choices_the_options

class UserRole(Enum):
    ADMIN = 'admin'
    USER = 'user'

class User(AbstractUser):
    objects = UserManager()

    id = models.AutoField(primary_key=True)
    email = models.EmailField(unique=True, blank=False)
    
    role = models.CharField(
        max_length=10,
        choices=choices_the_options(UserRole),
        default=UserRole.USER.value
    )
    
    USERNAME_FIELD = 'email'
    
    REQUIRED_FIELDS = []
    
    def __str__(self):
        return self.email
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        
        
