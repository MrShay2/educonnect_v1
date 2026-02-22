from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.text import slugify


class EduUser(AbstractUser):
    ROLE_CHOICES = (
    ('admin', 'Administrateur'),
    ('teacher', 'Professeur'),
    ('student', 'Eleve'),
    ('parent', 'Parent')
    )

    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    profil_pic = models.ImageField(upload_to='user/profile_pics/', null=True, blank=True , default="images/users.png")
    email = models.EmailField(max_length=254, unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def save(self, *args, **kwargs):
        if not self.username and self.first_name:
            base_username = slugify(self.first_name)
            username = base_username
            i = 1

            while EduUser.objects.filter(username=username).exists():
                username = f"{base_username}{i}"
                i += 1

            self.username = username

        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.first_name} {self.role}'
