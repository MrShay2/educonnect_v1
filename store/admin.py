from django.contrib import admin

from store.models import Produit, CategoryProduit, Order, Cart

admin.site.register(Produit)
admin.site.register(CategoryProduit)
admin.site.register(Order)
admin.site.register(Cart)
