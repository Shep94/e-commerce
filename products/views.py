from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Category, Product, ProductImage



def index(request, category_slug=None):

    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category) 

    return render(request, 'products/index.html', {'category': category, 'products': products, 'categories':categories})


def product_detail(request, slug):

    products = get_object_or_404(Product, slug=slug)
    images = products.images.all()
    categories = Category.objects.all()

    return render(request, 'products/products.html', { 'products':products, 'images':images, 'categories':categories})

def search(request):

    if request.method == 'POST':

        search = request.POST.get('search').title()
        print(search)

        

        categories = Category.objects.filter(title=search)
        products = Product.objects.filter(name=search)    

        return render(request, 'products/search.html', {'categories':categories,'products':products})