from django.db import models
from django.urls import reverse


# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=150, unique=True)
    slug = models.SlugField(
        max_length=200, unique=True, blank=True, null=True, verbose_name="URL"
    )

    class Meta:
        db_table = "categories"
        verbose_name = "category"
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(
        max_length=200, unique=True, blank=True, null=True, verbose_name="URL"
    )
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="products_images", blank=True, null=True)
    price = models.DecimalField(default=0.0, max_digits=7, decimal_places=2)
    discount = models.DecimalField(
        default=0.0, max_digits=4, decimal_places=2, verbose_name="Discount %"
    )
    quantity = models.PositiveIntegerField(default=0)
    # если удалить категорию - все продукты так же будут удалены
    category = models.ForeignKey(to=Category, on_delete=models.CASCADE)

    class Meta:
        db_table = "products"
        ordering = ("id",)

    def __str__(self):
        return self.name
    
    #посмотреть на сайте из админки
    def get_absolute_url(self):
        return reverse("catalog:product", kwargs={"product_slug": self.slug})
    

    def display_id(self):
        return f"{self.id:05}"


    def sell_price(self):
        if self.discount:
            return round(self.price - ((self.price * self.discount) / 100), 2)
            
        return self.price

