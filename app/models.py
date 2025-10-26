from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager

class Project(models.Model):
    name = models.CharField(max_length=20)

    class Meta:
        app_label = "app"



class UsersManager(BaseUserManager):
    def create_user(self, name, password=None, **extra_fields):
        if not name:
            raise ValueError("Имя пользователя обязательно")
        user = self.model(name=name, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, name, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(name, password, **extra_fields)

    def get_by_natural_key(self, name):
        return self.get(name=name)


class Users(AbstractBaseUser, PermissionsMixin):
    name = models.CharField(max_length=20, unique=True)
    status = models.CharField(max_length=20, default="user")
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = 'name'
    REQUIRED_FIELDS = []

    objects = UsersManager()

    def __str__(self):
        return self.name

    class Meta:
        app_label = "app"


class Written_off_time(models.Model):
    user_id = models.ForeignKey("Users", on_delete=models.CASCADE)
    date = models.DateField()
    quantity_hour = models.IntegerField()
    project = models.ForeignKey(Project, on_delete=models.CASCADE)

    class Meta:
        app_label = "app"
