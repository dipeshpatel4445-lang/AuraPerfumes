from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from products.views import about_page, contact_page
from django.contrib import admin

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('products.urls')),
    path('about/', about_page, name='about'),
    path('contact/', contact_page, name='contact'),
    path('cart/', include('cart.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    
admin.site.site_header = "Aura Perfumes Administration"
admin.site.site_title = "Aura Admin Portal"
admin.site.index_title = "Welcome to Aura Perfumes Dashboard"
    