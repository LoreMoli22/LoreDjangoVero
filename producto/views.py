

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse

def home_page(request):
    return HttpResponse("Welcome to my Django app!")

def product_list(request):
    products = ["Laptop", "Mouse", "Keyboard"]
    context = {'products': products}
    return render(request, 'products.html', context)
