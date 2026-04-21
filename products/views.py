from django.core.paginator import Paginator
from django.shortcuts import get_list_or_404, render
from django.http import HttpResponse, HttpRequest

from products.models import Product

# Create your views here.


def catalog(request: HttpRequest, category_slug) -> HttpResponse:

    page = request.GET.get('page', 1)

    if category_slug == "all-products":
        products = Product.objects.all()
    else:
        products = get_list_or_404(Product.objects.filter(category__slug=category_slug))
    
    #paginator section
    paginator = Paginator(products, 3)
    current_page = paginator.page(page)

    context: dict[str, object] = {
        "title": "Home - catalog",
        "products": current_page,
        "slug_url": category_slug
    }

    return render(request, "products/catalog.html", context)


def product(request: HttpRequest, product_slug) -> HttpResponse:

    product = Product.objects.get(slug=product_slug)
    context = {"product": product}

    return render(request, "products/product.html", context)
