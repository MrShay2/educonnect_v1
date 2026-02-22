from django.db import models
from django.urls import reverse
from django.utils.text import slugify

from accounts.models import EduUser

class CategoryProduit(models.Model):
    nom = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100)

    def __str__(self):
        return self.nom


class Produit(models.Model):
    thumbnail = models.ImageField(upload_to='product/thumbnail', null=True, blank=True)
    category = models.ForeignKey(CategoryProduit, on_delete=models.CASCADE)
    nom = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    desc = models.TextField()
    prix = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.PositiveIntegerField()
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nom

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nom)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('product_view', kwargs= {'slug': self.slug})

class Order(models.Model):
    user = models.ForeignKey(EduUser, on_delete=models.CASCADE)
    product = models.ForeignKey(Produit, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    ordered = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.product.nom} ({self.quantity})'

class Cart(models.Model):
    user = models.OneToOneField(EduUser, on_delete=models.CASCADE)
    orders = models.ManyToManyField(Order)
    ordered = models.BooleanField(default=False)
    created_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return self.user.username
