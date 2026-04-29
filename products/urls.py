from django.urls import URLPattern, path
from products import views

app_name = 'products'

urlpatterns: list[URLPattern] = [
    path('search/', views.CatalogView.as_view(), name='search'),
    path('<slug:category_slug>/', views.CatalogView.as_view(), name='index'),
    path('product/<slug:product_slug>/', views.ProductView.as_view(), name='product'),
]