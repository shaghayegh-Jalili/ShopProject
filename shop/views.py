from django.shortcuts import render
from . models import Product


def index(request):
    products = Product.objects.all() #we use this variable in order to use django orm and making queries
    return render(request,'index.html', {'products': products})
    # return redirect(reverse("shop:store"))


def store(request):
    return render(request,'store.html')


def checkout(request):
    return render(request,'checkout.html')


def product(request):
    return render(request,'product.html')
