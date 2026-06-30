"""
URL configuration for ecommerce_store project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Define URL patterns - includes admin panel and store app URLs
urlpatterns = [
    path('admin/', admin.site.urls),  # Django admin panel
    path('', include('store.urls')),  # Include all store app URLs
]

# Serve media files (uploaded product images) in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
