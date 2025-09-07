from django.db import models
from users.models import User
from PIL import Image
from io import BytesIO
from django.core.files import File
from django.conf import settings
from django.urls import reverse


class Subcategory(models.Model):
    name = models.CharField(max_length=50, unique=True)
    icon = models.FileField(upload_to='icons', null=True, blank=True)

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=70, unique=True)
    sub_category = models.ManyToManyField(Subcategory)

    def __str__(self):
        return self.name


class Product(models.Model):
    product_name = models.CharField(max_length=120)
    price = models.DecimalField(max_digits=9, decimal_places=2)
    description = models.TextField()
    quantity_in_warehouse = models.PositiveIntegerField(default=0)
    rating = models.PositiveIntegerField(default=0)
    length = models.CharField(max_length=10, default=0)
    width = models.CharField(max_length=10, default=0)
    height = models.CharField(max_length=10, default=0)
    main_foto = models.ImageField(upload_to='main_product_images')
    category = models.ForeignKey(to=Category, on_delete=models.CASCADE)

    def __str__(self):
        return f'Продукт {self.product_name} | Категория: {self.category.name}'


class ProductImage(models.Model):
    product = models.ForeignKey(Product, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='product_images')
    image_mini = models.ImageField(upload_to='mini_product_images/', blank=True)

    def __str__(self):
        return f'{self.product.product_name} Image'

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if self.image and not self.image_mini:
            img = Image.open(self.image)
            img = img.resize((104, 42))

            img_io = BytesIO()
            img.save(img_io, format='PNG', quality=100)
            img_file = File(img_io, name=self.image.name)

            self.image_mini.save(f'{self.image.name}', img_file, save=False)
        super().save(*args, **kwargs)


class BasketQuerySet(models.QuerySet):
    def total_sum(self):
        return sum(basket.sum() for basket in self)

    def total_quantity(self):
        return sum(basket.quantity for basket in self)


class Basket(models.Model):
    user = models.ForeignKey(to=User, on_delete=models.CASCADE)
    product = models.ForeignKey(to=Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=0)
    created_timestamp = models.DateTimeField(auto_now_add=True)
    product_name = models.CharField(max_length=120)
    price = models.DecimalField(max_digits=9, decimal_places=2)
    length = models.CharField(max_length=10, default=0)
    width = models.CharField(max_length=10, default=0)
    height = models.CharField(max_length=10, default=0)
    main_foto = models.ImageField(upload_to='main_product_images')
    order_date = models.DateTimeField(auto_now_add=True)

    objects = BasketQuerySet.as_manager()

    def __str__(self):
        return f'Корзина для: {self.user.username} | Продукт: {self.product.product_name}'

    def save(self, *args, **kwargs):
        self.product_name = self.product.product_name
        self.price = self.product.price
        self.length = self.product.length
        self.width = self.product.width
        self.height = self.product.height
        self.main_foto = self.product.main_foto

        super().save(*args, **kwargs)

    def sum(self):
        return self.product.price * self.quantity


class Messages(models.Model):
    name = models.CharField(max_length=70)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return f'Message from {self.name}'


class FavouriteProduct(models.Model):
    user = models.ForeignKey(to=User, on_delete=models.CASCADE)
    product = models.ForeignKey(to=Product, on_delete=models.CASCADE)

    product_name = models.CharField(max_length=120)
    price = models.DecimalField(max_digits=9, decimal_places=2)
    length = models.CharField(max_length=10, default=0)
    width = models.CharField(max_length=10, default=0)
    height = models.CharField(max_length=10, default=0)
    main_foto = models.ImageField(upload_to='main_product_images')
    category = models.CharField(max_length=50)

    def __str__(self):
        return f'Избранный продукт - <{self.product_name}> для пользователя - {self.user.username}'

    def save(self, *args, **kwargs):
        self.product_name = self.product.product_name
        self.price = self.product.price
        self.length = self.product.length
        self.width = self.product.width
        self.height = self.product.height
        self.main_foto = self.product.main_foto
        self.category = self.product.category

        super().save(*args, **kwargs)













