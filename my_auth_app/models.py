from django.contrib.auth.models import AbstractUser


class MyCustomUser(AbstractUser):
    class Meta:
        db_table = 'auth_user'
