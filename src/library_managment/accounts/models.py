from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

# Create your models here.


class CustomUserManager(BaseUserManager):
    def create_user_(self, name, email, phone, password):
        if not phone:
            raise ValueError("phone is required")
        elif not password:
            raise ValueError("you should enter password")
        elif not name:
            raise ValueError("name is required")

        email = self.normalize_email(email)
        user = self.model(name=name)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, name, password, email, phone):
        user = self.create_user_(
            name=name,
            email=self.normalize_email(email),
            phone=phone,
            password=password,

        )
        user.is_admin = True
        user.is_staff = True
        user.is_superuser = True
        user.is_active = True


class CustomUser(AbstractBaseUser):
    name = models.CharField(max_length=100, blank=False, unique=True)
    email = models.EmailField(max_length=100, blank=True)
    phone = models.CharField(max_length=10, blank=False)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=True)

    objects = CustomUserManager()

    USERNAME_FIELD = "name"
    REQUIRED_FIELDS = ["phone", "password"]

    def __str__(self):
        return self.name




























