from django.contrib import admin
from .models import Subcategory, Category, Product, ProductImage, FavouriteProduct, Basket, Messages


admin.site.register(Subcategory)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(ProductImage)
admin.site.register(FavouriteProduct)
admin.site.register(Basket)
admin.site.register(Messages)