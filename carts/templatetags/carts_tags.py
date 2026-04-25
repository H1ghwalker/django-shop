from django import template

from carts.models import Cart

register = template.Library()

@register.simple_tag()
# выбирает все корзины конкретного пользователя
def user_carts(request):
    if request.user.is_authenticated:
        return Cart.objects.filter(user=request.user)