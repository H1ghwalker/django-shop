from django.shortcuts import render
from django.http import HttpResponse, HttpRequest

from products.models import Category

# Controllers


def index(request: HttpRequest) -> HttpResponse:

    categories = Category.objects.all()

    context: dict[str, object] = {
        "title": "HorecaSHOP - main page",
        "content": "Магазин HorecaSHOP",
        'categories': categories
    }

    return render(request, "main/index.html", context)


def about(request: HttpRequest) -> HttpResponse:

    context: dict[str, object] = {
        "title": "HorecaSHOP - about page",
        "content": "About US",
        "text_on_page": "Some text for ABOUT US PAGE",
    }

    return render(request, "main/about.html", context)
