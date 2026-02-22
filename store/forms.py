from django import forms

from store.models import Produit


class ProductForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = ['thumbnail', 'nom', 'category', 'desc', 'prix', 'stock']