from django.urls import path

from store.views import store, produtc_view, add_to_cart, cart, create_product, delete_product

urlpatterns = [
    path('', store, name='store'),
    path('<slug:slug>', produtc_view, name='product_view'),
    path('<slug:slug>/add-to-cart/', add_to_cart, name='add_to_cart'),
    path('cart/', cart, name='cart'),
    path('create_product/', create_product, name='create_product'),
    path('delete/', delete_product, name='delete_product'),

]