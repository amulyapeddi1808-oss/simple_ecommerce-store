"""
Views for the e-commerce store application.
Handles all page rendering and business logic.
"""

import uuid
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse
from .models import Product, Category, Cart, CartItem, Order, OrderItem
from .forms import RegisterForm, LoginForm, CheckoutForm, SearchForm


# ==================== AUTHENTICATION VIEWS ====================

def register(request):
    """
    User registration view
    Handles user account creation with validation
    """
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Create an empty cart for the new user
            Cart.objects.create(user=user)
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = RegisterForm()
    
    return render(request, 'register.html', {'form': form})


def login_view(request):
    """
    User login view
    Authenticates user credentials
    """
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            
            # Try to authenticate as username first, then as email
            user = authenticate(request, username=username, password=password)
            if user is None:
                # Try authenticating with email
                from django.contrib.auth.models import User
                try:
                    user_obj = User.objects.get(email=username)
                    user = authenticate(request, username=user_obj.username, password=password)
                except User.DoesNotExist:
                    user = None
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('home')
            else:
                messages.error(request, 'Invalid username/email or password.')
    else:
        form = LoginForm()
    
    return render(request, 'login.html', {'form': form})


def logout_view(request):
    """
    User logout view
    Clears user session and logs out
    """
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')


# ==================== PRODUCT VIEWS ====================

def home(request):
    """
    Homepage view
    Displays featured and latest products
    """
    # Get featured products
    featured_products = Product.objects.filter(is_featured=True)[:6]
    # Get latest products
    latest_products = Product.objects.all()[:6]
    # Get all categories
    categories = Category.objects.all()
    
    context = {
        'featured_products': featured_products,
        'latest_products': latest_products,
        'categories': categories,
    }
    return render(request, 'index.html', context)


def products_list(request):
    """
    Products listing view
    Displays all products with filtering options
    """
    products = Product.objects.all()
    categories = Category.objects.all()
    
    # Filter by category if provided
    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    context = {
        'products': products,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
    }
    return render(request, 'products.html', context)


def product_detail(request, product_id):
    """
    Product detail view
    Shows detailed information about a specific product
    """
    product = get_object_or_404(Product, id=product_id)
    # Get related products from same category
    related_products = Product.objects.filter(category=product.category).exclude(id=product_id)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'product_detail.html', context)


def search(request):
    """
    Search view
    Searches products by name and description
    """
    search_query = request.GET.get('search', '')
    products = []
    
    if search_query:
        products = Product.objects.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    categories = Category.objects.all()
    
    context = {
        'products': products,
        'categories': categories,
        'search_query': search_query,
    }
    return render(request, 'products.html', context)


# ==================== CART VIEWS ====================

def cart_view(request):
    """
    Shopping cart view
    Displays items in user's cart
    """
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
        cart_items = cart.items.all()
        cart_total = cart.get_cart_total()
    else:
        cart_items = []
        cart_total = 0
    
    context = {
        'cart_items': cart_items,
        'cart_total': cart_total,
    }
    return render(request, 'cart.html', context)


@login_required(login_url='login')
def add_to_cart(request, product_id):
    """
    Add product to cart view
    Adds or updates quantity of product in cart
    """
    product = get_object_or_404(Product, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    
    # Get quantity from POST request, default to 1
    quantity = int(request.POST.get('quantity', 1))
    
    # Check if product is already in cart
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': quantity}
    )
    
    if not created:
        # If already in cart, update quantity
        cart_item.quantity += quantity
        cart_item.save()
    
    messages.success(request, f'{product.name} added to cart!')
    return redirect('cart')


@login_required(login_url='login')
def remove_from_cart(request, item_id):
    """
    Remove item from cart view
    """
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    product_name = cart_item.product.name
    cart_item.delete()
    messages.success(request, f'{product_name} removed from cart.')
    return redirect('cart')


@login_required(login_url='login')
def update_cart(request, item_id):
    """
    Update cart item quantity view
    """
    if request.method == 'POST':
        cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
        quantity = int(request.POST.get('quantity', 1))
        
        if quantity <= 0:
            cart_item.delete()
            messages.success(request, 'Item removed from cart.')
        else:
            cart_item.quantity = quantity
            cart_item.save()
            messages.success(request, 'Cart updated.')
    
    return redirect('cart')


# ==================== CHECKOUT VIEWS ====================

@login_required(login_url='login')
def checkout(request):
    """
    Checkout view
    Displays checkout form for order placement
    """
    cart = get_object_or_404(Cart, user=request.user)
    cart_items = cart.items.all()
    cart_total = cart.get_cart_total()
    
    # Redirect if cart is empty
    if not cart_items.exists():
        messages.warning(request, 'Your cart is empty.')
        return redirect('products')
    
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # Create order
            order_id = f"ORD-{uuid.uuid4().hex[:8].upper()}"
            
            order = Order.objects.create(
                user=request.user,
                order_id=order_id,
                customer_name=form.cleaned_data['customer_name'],
                email=form.cleaned_data['email'],
                phone=form.cleaned_data['phone'],
                address=form.cleaned_data['address'],
                city=form.cleaned_data['city'],
                state=form.cleaned_data['state'],
                pincode=form.cleaned_data['pincode'],
                total_price=cart_total,
                payment_method=form.cleaned_data['payment_method'],
            )
            
            # Create order items from cart items
            for cart_item in cart_items:
                OrderItem.objects.create(
                    order=order,
                    product=cart_item.product,
                    quantity=cart_item.quantity,
                    price=cart_item.product.get_discounted_price(),
                )
                
                # Update product stock
                product = cart_item.product
                product.stock -= cart_item.quantity
                product.save()
            
            # Clear cart
            cart.items.all().delete()
            
            messages.success(request, 'Order placed successfully!')
            return redirect('order_success', order_id=order.id)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CheckoutForm()
    
    context = {
        'form': form,
        'cart_items': cart_items,
        'cart_total': cart_total,
    }
    return render(request, 'checkout.html', context)


def order_success(request, order_id):
    """
    Order success view
    Displays confirmation after successful order
    """
    order = get_object_or_404(Order, id=order_id)
    
    # Check if user can view this order
    if order.user != request.user and not request.user.is_staff:
        messages.error(request, 'Unauthorized access.')
        return redirect('home')
    
    order_items = order.items.all()
    
    context = {
        'order': order,
        'order_items': order_items,
    }
    return render(request, 'order_success.html', context)


# ==================== ERROR VIEWS ====================

def page_not_found(request, exception):
    """
    404 Error page view
    """
    return render(request, '404.html', status=404)


def server_error(request):
    """
    500 Error page view
    """
    return render(request, '500.html', status=500)
