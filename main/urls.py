from django.urls import URLPattern, path
from main import views

app_name = 'main'

urlpatterns: list[URLPattern] = [
    path('', views.IndexView.as_view(), name='index'),
    path('about/', views.AboutView.as_view(), name='about'),
]