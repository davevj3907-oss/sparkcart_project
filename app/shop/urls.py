from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('about/', views.about_us, name='about_us'),
    
    # Cart URLs
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/add-quick/<int:product_id>/', views.cart_add_quick, name='cart_add_quick'),
    path('cart/remove/<int:product_id>/<str:size>/', views.cart_remove, name='cart_remove'),
    
    # Wishlist URLs
    path('wishlist/', views.wishlist_detail, name='wishlist_detail'),
    path('wishlist/toggle/<int:product_id>/', views.wishlist_toggle, name='wishlist_toggle'),
    
    # Product & Category URLs (Keep at bottom)
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('product/<int:product_id>/review/', views.add_review, name='add_review'),
    path('<slug:category_slug>/', views.product_list, name='product_list_by_category'),
]
