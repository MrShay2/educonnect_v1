from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse

from store.forms import ProductForm
from store.models import Produit, Cart, Order


@login_required
def store(request):
    products = Produit.objects.all().order_by('nom', '-created_at')
    return render(request, 'base_store.html', {'products': products})

def produtc_view(request, slug):
    product = get_object_or_404(Produit, slug=slug)
    return render(request, 'product_view.html', {'product': product})

def add_to_cart(request, slug):
    user = request.user
    product = get_object_or_404(Produit, slug=slug)

    cart, _ = Cart.objects.get_or_create(user=user)
    order, created = Order.objects.get_or_create(user=user, product=product)

    if created:
        cart.orders.add(order)
        cart.save()
    else:
        if order.quantity < product.stock:
            order.quantity += 1
            order.quantity -= product.stock
            order.save()
        else:
            messages.error(request, "Commande supérieur au stock!")

    return redirect(reverse('product_view', kwargs={'slug': product.slug}))

def cart(request):
    cart = get_object_or_404(Cart, user=request.user)
    return render(request, 'cart.html', {'orders': cart.orders.all()})

@login_required
def create_product(request):
    user = request.user
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.user = user
            product.save()
            return redirect('store')
    else:
        form = ProductForm()
    return render(request, 'product_form.html', {'form': form})

def delete_product(request):
    if cart := request.user.cart:
        cart.orders.all().delete()
        cart.delete()

    return redirect('store')