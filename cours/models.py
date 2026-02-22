from django.db import models
from django.utils.text import slugify
from accounts.models import EduUser


class PrincipalBranche(models.Model):
    nom = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)

    def __str__(self):
        return self.nom

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nom)
        super().save(*args, **kwargs)

class Course(models.Model):
    nom = models.CharField(max_length=200)
    branche = models.ForeignKey(PrincipalBranche, on_delete=models.CASCADE)
    titulaire = models.ForeignKey(EduUser, on_delete=models.CASCADE)
    slug = models.SlugField(unique=True, blank=True)
    desc = models.TextField()
    ponderation = models.IntegerField()
    fichier_pdf = models.FileField(upload_to='courses/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nom

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nom)
        super().save(*args, **kwargs)

class VideoCourse(models.Model):
    thumbnail = models.ImageField(upload_to='courses/', blank=True, null=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    nom = models.CharField(max_length=200)
    branche = models.ForeignKey(PrincipalBranche, on_delete=models.CASCADE)
    titulaire = models.ForeignKey(EduUser, on_delete=models.CASCADE)
    slug = models.SlugField(unique=True, blank=True)
    desc = models.TextField()
    ponderation = models.IntegerField()
    fichier_video = models.FileField(upload_to='courses/videos/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nom

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nom)
        super().save(*args, **kwargs)
