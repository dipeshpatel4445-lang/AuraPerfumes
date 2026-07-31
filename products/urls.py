from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('perfumes/', views.perfume_list, name='perfume_list'),
    path('perfume/<int:pk>/', views.perfume_detail, name='perfume_detail'),
]