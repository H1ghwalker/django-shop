from typing import Any

from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
from django.views.generic import TemplateView

from products.models import Category

# Controllers



class IndexView(TemplateView):
    template_name = "main/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Horeca Brovary - Головна сторінка"
        context["content"] = "Horeca Brovary"

        return context


# def index(request: HttpRequest) -> HttpResponse:

#     context: dict[str, object] = {
#         "title": "HorecaSHOP - main page",
#         "content": "Магазин HorecaSHOP",

#     }

#     return render(request, "main/index.html", context)


class AboutView(TemplateView):
    template_name = "main/about.html"


    def get_context_data(self, **kwargs: Any):
        context = super().get_context_data(**kwargs)
        context["title"] = "Horeca Brovary - Про нас"
        context["content"] = "Про нас"
        context["text_on_page"] = "Опис магазину Horeca Brovary"
        return context


# def about(request: HttpRequest) -> HttpResponse:

#     context: dict[str, object] = {
#         "title": "HorecaSHOP - about page",
#         "content": "About US",
#         "text_on_page": "Some text for ABOUT US PAGE",
#     }

#     return render(request, "main/about.html", context)
