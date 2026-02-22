from django import forms

from blog.models import Article


class PostForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['thumbnail', 'titre', 'category', 'content']
