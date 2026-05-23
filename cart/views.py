from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from store.models import Product
from .models import Cart, CartItem


def get_or_create_cart(request):
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
    else:
        if not request.session.session_key:
            request.session.create()
        cart, _ = Cart.objects.get_or_create(session_key=request.session.session_key)
    return cart


def cart_detail(request):
    cart = get_or_create_cart(request)
    return render(request, 'cart/cart.html', {'cart': cart})


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, available=True)
    cart = get_or_create_cart(request)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        if item.quantity < product.stock:
            item.quantity += 1
            item.save()
            messages.success(request, f'Updated {product.name} quantity.')
        else:
            messages.warning(request, f'Sorry, only {product.stock} in stock.')
    else:
        messages.success(request, f'{product.name} added to cart!')
    return redirect(request.META.get('HTTP_REFERER', 'store:home'))


def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    cart = get_or_create_cart(request)
    if item.cart == cart:
        item.delete()
        messages.success(request, 'Item removed from cart.')
    return redirect('cart:cart_detail')


def update_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    cart = get_or_create_cart(request)
    if item.cart == cart:
        qty = int(request.POST.get('quantity', 1))
        if qty > 0 and qty <= item.product.stock:
            item.quantity = qty
            item.save()
        elif qty <= 0:
            item.delete()
    return redirect('cart:cart_detail')
