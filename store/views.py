from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import Product, Order, OrderItem

def home(request):
    products = Product.objects.all()
    return render(request, 'store/home.html', {'products': products})

def cart(request):
    return render(request, 'store/cart.html')


def checkout(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        import json
        cart = request.POST.get('cart')
        cart_items = json.loads(cart)

        total = sum(
            float(item['price']) * int(item['quantity'])
            for item in cart_items
        )

        order = Order.objects.create(
    customer_name=name,
    user=request.user if request.user.is_authenticated else None,
    email=email,
    phone=phone,
    address=address,
    total_amount=total
)

        for item in cart_items:
            product = Product.objects.get(name=item['name'])

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item['quantity']
            )

        return render(request, 'store/success.html')

    return render(request, 'store/checkout.html')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'store/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        messages.error(request, 'Invalid username or password')

    return render(request, 'store/login.html')


def user_logout(request):
    logout(request)
    return redirect('home')
@login_required
def order_history(request):
    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'store/order_history.html',
        {'orders': orders}
    )
