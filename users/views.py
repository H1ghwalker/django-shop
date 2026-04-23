from django.shortcuts import render

# Create your views here.
def login(request):
    context = {
        'title': 'HORECA - Авторизація',
    }

    return render(request, 'users/login.html', context)

def registration(request):
    context = {
        'title': 'HORECA - Реєстрація',
    }

    return render(request, 'users/registration.html', context)

def profile(request):
    context = {
        'title': 'HORECA - Особистий кабінет',
    }

    return render(request, 'users/profile.html', context)

def logout(request):
    context = {
        'title': 'HORECA - Вихід',
    }

    return render(request, '', context)