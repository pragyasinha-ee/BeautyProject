from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.services, name='services'),
    path('add_service/', views.add_service, name='add_service'),
    path('booking/', views.booking, name='booking'),
    path('products/', views.products, name='products'),
    path('branches/', views.branches, name='branches'),
    path('buy/<str:product_name>/', views.buy_product, name='buy_product'),
    path('book/', views.book_service, name='book_service'),
    path('booking-success/', views.booking_success, name='booking_success'),
]