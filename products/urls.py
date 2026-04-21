from django.urls import URLPattern, path
from products import views

app_name = 'products'

urlpatterns: list[URLPattern] = [
    path('<slug:category_slug>/', views.catalog, name='index'),
    path('<slug:category_slug>/<int:page>/', views.catalog, name='index'),
    path('product/<slug:product_slug>/', views.product, name='product'),
]