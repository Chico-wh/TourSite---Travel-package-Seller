from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
from PIL import Image

class User(AbstractBaseUser, PermissionsMixin):
    First_name = models.CharField(max_length=100, null=False)
    Second_name = models.CharField(max_length=100, null=False)
    Email = models.EmailField(max_length=100, null=False, unique=True)  # Torne o email único
    Age = models.IntegerField(null=False, verbose_name='Age')
    Profile_image = models.ImageField(upload_to='profile_image', blank=True, null=True)
    Date_created = models.DateTimeField(auto_now_add=True)
    Date_updated = models.DateTimeField(auto_now=True)
    Password = models.CharField(max_length=128, null=False)  # Tornei a senha um campo do tipo CharField

    USERNAME_FIELD = 'Email'  # Alterei para refletir o campo correto
    REQUIRED_FIELDS = ['First_name', 'Second_name', 'Age']

    def __str__(self):
        return f"{self.First_name} {self.Second_name}"

    # Sobrescrevendo o método save() para hashear senhas
    def save(self, *args, **kwargs):
        if not self.pk:  # Apenas hashear senhas ao criar novos usuários
            self.set_password(self.Password)
        super().save(*args, **kwargs)

