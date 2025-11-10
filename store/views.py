
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Order, OrderItem
from django.urls import reverse
from django.views.decorators.http import require_POST

def index(request):
    products = Product.objects.all()
    return render(request, 'store/index.html', {'products': products})

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'store/product_detail.html', {'product': product})
@require_POST
def add_to_cart(request, slug):
    product = get_object_or_404(Product, slug=slug)
    cart = request.session.get('cart', {})
    qty = int(request.POST.get('quantity', 1))

    if slug in cart:
        cart[slug]['quantity'] += qty
    else:
        cart[slug] = {
            'title': product.title,
            'price': str(product.price),
            'quantity': qty,
            'image': product.image.url if product.image else ''
        }

    request.session['cart'] = cart
    return redirect('store:cart')

def cart_view(request):
    cart = request.session.get('cart', {})
    # compute totals
    total = 0
    items = []
    for slug, data in cart.items():
        subtotal = float(data['price'])*data['quantity']
        total += subtotal
        items.append({'slug': slug, 'title': data['title'], 'price': data['price'], 'quantity': data['quantity'], 'subtotal': subtotal, 'image': data.get('image','')})
    return render(request, 'store/cart.html', {'items': items, 'total': total})

@require_POST
def remove_from_cart(request, slug):
    cart = request.session.get('cart', {})
    if slug in cart:
        del cart[slug]
        request.session['cart'] = cart
    return redirect('store:cart')

def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('store:index')
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        address = request.POST.get('address')
        order = Order.objects.create(name=name, email=email, address=address)
        total = 0
        for slug, data in cart.items():
            price = float(data['price'])
            qty = data['quantity']
            total += price*qty
            # product link may be missing if product removed; try to find
            prod = Product.objects.filter(slug=slug).first()
            OrderItem.objects.create(order=order, product=prod, quantity=qty, price=price)
        order.total = total
        order.save()
        # clear cart
        request.session['cart'] = {}
        return render(request, 'store/order_success.html', {'order': order})
    return render(request, 'store/checkout.html', {})

