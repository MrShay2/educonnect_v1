from django.contrib import admin

from blog.models import Article, Comment, ArticleCategory

admin.site.register(Article)
admin.site.register(Comment)
admin.site.register(ArticleCategory)
