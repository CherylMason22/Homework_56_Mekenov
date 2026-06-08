from django.contrib import admin
from django.urls import path
from webapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.products_view, name='products_view'),
    path('products/', views.products_view, name='products_view_alt'),
    path('products/<int:pk>/', views.product_view, name='product_view'),
    path('products/add/', views.product_add_view, name='product_add'),
    path('products/<int:pk>/edit/', views.product_edit_view, name='product_edit'),
    path('products/<int:pk>/delete/', views.product_delete_view, name='product_delete'),
    path('products/category/<slug:slug>/', views.category_products_view, name='category_products_view'),
    path('categories/', views.categories_view, name='categories_view'),
    path('categories/add/', views.category_add_view, name='category_add'),
    path('categories/<int:pk>/edit/', views.category_edit_view, name='category_edit'),
    path('categories/<int:pk>/delete/', views.category_delete_view, name='category_delete'),
]