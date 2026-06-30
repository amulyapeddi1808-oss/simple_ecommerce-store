"""
Django admin configuration for the e-commerce store.
Customizes the admin interface for managing products, orders, etc.
"""

from django.contrib import admin
from .models import Category, Product, Cart, CartItem, Order, OrderItem


# ==================== CATEGORY ADMIN ====================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """
    Admin interface for Product Categories
    """
    list_display = ('name', 'created_at')
    search_fields = ('name',)
    list_filter = ('created_at',)
    ordering = ('name',)


# ==================== PRODUCT ADMIN ====================

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """
    Admin interface for Products
    """
    list_display = ('name', 'category', 'price', 'discount', 'stock', 'is_featured', 'created_at')
    list_filter = ('category', 'is_featured', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Product Information', {
            'fields': ('name', 'description', 'category', 'image', 'is_featured')
        }),
        ('Pricing & Stock', {
            'fields': ('price', 'discount', 'stock')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    ordering = ('-created_at',)


# ==================== CART ADMIN ====================

class CartItemInline(admin.TabularInline):
    """
    Inline admin interface for Cart Items
    """
    model = CartItem
    extra = 0
    readonly_fields = ('added_at',)


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    """
    Admin interface for Shopping Carts
    """
    list_display = ('user', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [CartItemInline]


# ==================== ORDER ADMIN ====================

class OrderItemInline(admin.TabularInline):
    """
    Inline admin interface for Order Items
    """
    model = OrderItem
    extra = 0
    readonly_fields = ('product', 'quantity', 'price')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """
    Admin interface for Orders
    """
    list_display = ('order_id', 'customer_name', 'email', 'total_price', 'status', 'payment_method', 'created_at')
    list_filter = ('status', 'payment_method', 'created_at')
    search_fields = ('order_id', 'customer_name', 'email', 'phone')
    readonly_fields = ('order_id', 'created_at', 'updated_at')
    fieldsets = (
        ('Order Information', {
            'fields': ('order_id', 'user', 'total_price', 'status')
        }),
        ('Customer Information', {
            'fields': ('customer_name', 'email', 'phone')
        }),
        ('Delivery Address', {
            'fields': ('address', 'city', 'state', 'pincode')
        }),
        ('Payment Information', {
            'fields': ('payment_method',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    inlines = [OrderItemInline]
    ordering = ('-created_at',)


# ==================== ADMIN SITE CUSTOMIZATION ====================

# Customize admin site header
admin.site.site_header = 'Simple E-Commerce Store Admin'
admin.site.site_title = 'Admin Panel'
admin.site.index_title = 'Welcome to Admin Dashboard'
