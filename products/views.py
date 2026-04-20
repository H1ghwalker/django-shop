from django.shortcuts import render
from django.http import HttpResponse, HttpRequest

from products.models import Product

# Create your views here.


def catalog(request: HttpRequest) -> HttpResponse:
    
    products = Product.objects.all()

    context: dict[str, object] = {
        "title": "Home - catalog",
        "products": products
    }
    return render(request, "products/catalog.html", context)


def product(request: HttpRequest) -> HttpResponse:
    return render(request, "products/product.html")
