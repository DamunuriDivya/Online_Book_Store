from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('books/', views.book_list, name='book_list'),

    path('book/<int:id>/', views.book_detail, name='book_detail'),

    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),

    path('cart/', views.cart, name='cart'),

    path('remove-from-cart/<int:id>/', views.remove_from_cart, name='remove_from_cart'),

    path('register/', views.register, name='register'),

    path('login/', views.user_login, name='login'),

    path('logout/', views.user_logout, name='logout'),

    path('add-to-wishlist/<int:id>/', views.add_to_wishlist, name='add_to_wishlist'),

    path('wishlist/', views.wishlist, name='wishlist'),

    # Payment Page
    path('payment/', views.payment, name='payment'),

    # Order Success Page
    path('order-success/<int:order_id>/', views.order_success, name='order_success'),
    path('about/', views.about, name='about'),

path('contact/', views.contact, name='contact'),
path('profile/', views.profile, name='profile'),

]