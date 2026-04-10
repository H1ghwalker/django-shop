from django.shortcuts import render
from django.http import HttpResponse, HttpRequest

# Controllers

def index(request: HttpRequest ) -> HttpResponse:
    
    context: dict = {
        'title': 'HorecaSHOP',
        'heading': 'about us',
        'post': ['first post', 'second post']
    }

    return render(request, 'main/index.html', context)

def about(request: HttpRequest) -> HttpResponse:
    return HttpResponse('About page')