from django.db import models
from django.utils.text import slugify


# Create your models here.
class ArticleCategory(models.Model):
    category_thumbunail = models.ImageField(upload_to='category/thumbnail/', blank=True, null=True)
    nom = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100)

    class Meta:
        ordering = ['nom']

    def __str__(self):
        return self.nom

class Article(models.Model):
    thumbnail = models.ImageField(upload_to='articles/thumbnail/', blank=True, null=True)
    titre = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100)
    author = models.ForeignKey('accounts.EduUser', on_delete=models.CASCADE)
    category = models.ForeignKey('ArticleCategory', on_delete=models.CASCADE)
    content = models.TextField()
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    likes = models.ManyToManyField('accounts.EduUser', related_name='liked_posts', blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titre)
        super().save(*args, **kwargs)

    def total_likes(self):
        return self.likes.count()

    def __str__(self):
        return self.titre

class Comment(models.Model):
    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    user = models.ForeignKey(
        'accounts.EduUser',
        on_delete=models.CASCADE
    )

    parent = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name='replies'
    )

    contenu = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f'Commenté par {self.user}'



