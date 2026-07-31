from django.urls import path
from . import views

app_name = 'cart'

urlpatterns = [
    path('', views.cart_detail, name='cart_detail'),
    path('add/<int:perfume_id>/', views.add_to_cart, name='add_to_cart'),
    path('increase/<int:item_id>/', views.cart_increase, name='cart_increase'),
    path('decrease/<int:item_id>/', views.cart_decrease, name='cart_decrease'),
    path('remove/<int:item_id>/', views.cart_remove, name='cart_remove'),
    path('checkout/', views.checkout, name='checkout'),
    path('place-order/', views.place_order, name='place_order'),
]