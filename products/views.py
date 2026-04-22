from django.core.paginator import Paginator
from django.shortcuts import get_list_or_404, render
from django.http import HttpResponse, HttpRequest

from products.models import Product
from products.utils import q_search

# Create your views here.


def catalog(request: HttpRequest, category_slug=None) -> HttpResponse:

    page = request.GET.get('page', 1)
    on_sale = request.GET.get('on_sale', None)
    order_by = request.GET.get('order_by', None)
    query = request.GET.get('q', None)

    if category_slug == "all-products":
        products = Product.objects.all()
    elif query:
        products = q_search(query)
    else:
        products = get_list_or_404(Product.objects.filter(category__slug=category_slug))

    if on_sale:
        products = products.filter(discount__gt=0)

    if order_by and order_by != "default":
        products = products.order_by(order_by)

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
