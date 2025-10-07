from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, CustomUserManager


class UserAdminCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ["name", "email", "phone"]


