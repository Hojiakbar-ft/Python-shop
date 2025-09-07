from django.urls import path
from .views import index, favourites, add_favourite, delete_favourite, basket, basket_add, basket_remove, about, contact, product_info, product_search


urlpatterns = [
    path('', index, name='index'),
    path('filter/<int:category_id>/', index, name='filter'),
    path('favourites/', favourites, name='favourites'),
    path('favourites/add/<int:product_id>/', add_favourite, name='add_favourite'),
    path('favourites/delete/<int:product_id>/', delete_favourite, name='delete_favourite'),
    path('basket/', basket, name='basket'),
    path('basket/add/<int:product_id>/', basket_add, name='basket_add'),
    path('basket/remove/<int:basket_id>/', basket_remove, name='basket_remove'),
    path('about_us/', about, name='about'),
    path('contacts/', contact, name='contact'),
    path('product/<int:product_id>/', product_info, name='product_info'),
    path('search/', product_search, name='product_search'),
]
