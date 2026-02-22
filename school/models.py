import uuid
from django.db import models
from django.utils.timezone import now

from accounts.models import EduUser


class Ecole(models.Model):
    embleme = models.ImageField(upload_to='ecoles/emblemes/', blank=True)
    nom = models.CharField(max_length=200)
    descript = models.TextField()
    adresse = models.TextField()
    bp = models.CharField(max_length=10)
    admin = models.ForeignKey(EduUser, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('bp', 'nom')

    def __str__(self):
        return self.nom


class AnneScolaire(models.Model):
    ecole = models.ForeignKey(Ecole, on_delete=models.CASCADE, related_name='annees_scolaires')
    nom = models.CharField(max_length=10)
    date_debut = models.DateField()
    date_fin = models.DateField()

    def __str__(self):
        return self.nom

class NiveauScolaire(models.Model):
    nom = models.CharField(max_length=10)
    ecole = models.ForeignKey(Ecole, on_delete=models.CASCADE, related_name='niveaux_scolaires')

    def __str__(self):
        return self.nom

class Option(models.Model):
    nom = models.CharField(max_length=10)
    ecole = models.ForeignKey(Ecole, on_delete=models.CASCADE, related_name='options')

    def __str__(self):
        return self.nom

class Classe(models.Model):
    CLASSE = (
    ('1ère', '1ère'),
    ('2ème', '2ème'),
    ('3ème', '3ème'),
    ('4ème', '4ème'),
    ('5ème', '5ème'),
    ('6ème', '6ème'),
    )
    nom = models.CharField(max_length=10, choices=CLASSE)
    niveau = models.ForeignKey(NiveauScolaire, on_delete=models.CASCADE)
    option = models.ForeignKey(Option, on_delete=models.CASCADE, blank=True, null=True)
    annee_scolaire = models.ForeignKey(AnneScolaire, on_delete=models.CASCADE)
    ecole = models.ForeignKey(Ecole, on_delete=models.CASCADE, related_name='classes', null=True, blank=True)

    class Meta:
        unique_together = ('nom', 'ecole')

    def __str__(self):
        return self.nom


def student_id(request):
    return f"EDU-{uuid.uuid4().hex[:8].upper()}"


import uuid

class Eleve(models.Model):
    GENRE_CHOICES = (
        ('F', 'Fille'),
        ('M', 'Garçon'),
    )

    matricule = models.CharField(max_length=20, unique=True, editable=False)
    photo_passport = models.ImageField(upload_to='eleves/profil/', blank=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField()
    genre = models.CharField(max_length=1, choices=GENRE_CHOICES)

    classe = models.ForeignKey(Classe, on_delete=models.CASCADE)
    ecole = models.ForeignKey(Ecole, on_delete=models.CASCADE)
    niveau = models.ForeignKey(NiveauScolaire, on_delete=models.CASCADE)
    option = models.ForeignKey(Option, on_delete=models.CASCADE, blank=True, null=True)

    user = models.OneToOneField(EduUser, null=True, blank=True, on_delete=models.SET_NULL)

    class Meta:
        unique_together = ('nom', 'prenom')

    def save(self, *args, **kwargs):
        if not self.matricule:
            if not self.matricule:
                self.matricule = f"E{self.ecole.id}-{uuid.uuid4().hex[:6]}"
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nom} {self.prenom}"
