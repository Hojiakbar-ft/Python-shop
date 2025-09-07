from functools import total_ordering

from django.shortcuts import render, HttpResponseRedirect, reverse, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.contrib import messages
from django.conf import settings

from .forms import MessageForm
from .models import Product, Basket, FavouriteProduct, ProductImage, Category, Subcategory


def index(request, category_id=None):
    if category_id:
        category_list = Category.objects.filter(sub_category=category_id)
        products = []
        for category in category_list:
            product_list = Product.objects.filter(category=category)
            for i in product_list:
                if i is not None:
                    products.append(i)
    else:
        products = Product.objects.all()
    sub_categories = Subcategory.objects.all()
    context = {
        'title': 'Store',
        'products': products,
        'subcategories': sub_categories
    }
    return render(request, 'main_index.html', context)


@login_required
def favourites(request):
    favourite_products = FavouriteProduct.objects.filter(user=request.user)
    context = {
        'title': 'Favourites',
        'products': favourite_products
    }
    return render(request, 'favourite_products.html', context)


@login_required
def add_favourite(request, product_id):
    product = Product.objects.get(id=product_id)
    favourite, created = FavouriteProduct.objects.get_or_create(user=request.user, product=product)
    if created:
        messages.success(request, f'Продукт {product.product_name} добавлен в избранное!')
    else:
        messages.info(request, f'Продукт {product.product_name} уже находится в избранном!')
    return HttpResponseRedirect(reverse('products:index'))


@login_required
def delete_favourite(request, product_id):
    product = FavouriteProduct.objects.get(id=product_id)
    product.delete()
    return HttpResponseRedirect(request.META['HTTP_REFERER'])

@login_required
def basket(request):
    product = Product.objects.all()[:4]
    basket_products = Basket.objects.filter(user=request.user)
    total_quantity = basket_products.total_quantity()
    total_price = basket_products.total_sum()
    context = {
        'title': 'Basket',
        'products_box': basket_products,
        'total_quantity': total_quantity,
        'total_price': total_price,
        'product_list': product,
    }
    return render(request, 'basket1.html', context)

@login_required
def basket_add(request, product_id):
    product = Product.objects.get(id=product_id)
    basket = Basket.objects.filter(user=request.user)

    if not basket.exists():
        Basket.objects.create(user=request.user, product=product, quantity=1)
    else:
        basket_box = basket.first()
        basket_box.quantity += 1
        basket_box.save()
    return HttpResponseRedirect(request.META['HTTP_REFERER'])

@login_required
def basket_remove(request, basket_id):
    basket_obj = Basket.objects.get(id=basket_id)
    basket_obj.delete()
    return HttpResponseRedirect(request.META['HTTP_REFERER'])

def about(request):
    return render(request, 'about_us.html')

def contact(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Message was successfully sent!')
            return HttpResponseRedirect(reverse('products:index'))
        else:
            messages.error(request, 'Something went wrong!')
    else:
        form = MessageForm()
    context = {
        'title': 'Contacts',
        'form': form,
    }
    return render(request, 'contacts.html', context)


def product_info(request, product_id):
    product_box = Product.objects.all()
    main_product = Product.objects.filter(id=product_id)[0]
    product_main_picture = ProductImage.objects.filter(product=product_id)[0]
    product_pictures = ProductImage.objects.filter(product=product_id)[1:]
    context = {
        'title': 'Product',
        'products': product_box,
        'main_product': main_product,
        'main_photo': product_main_picture,
        'photos': product_pictures,
    }
    return render(request, 'product_info.html', context)

def product_search(request):
    query = request.GET.get('q')
    if query:
        product = Product.objects.filter(product_name__icontains=query)
    else:
        product = Product.objects.all()
    return render(request, 'main_index.html', {'products': product, 'query': query})
