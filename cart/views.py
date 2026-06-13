from django.shortcuts import render, redirect, get_object_or_404



from products.models import Product, Category
from .cart import Cart



#cart view
def index(request):
    cart = Cart(request)
    categories = Category.objects.all()
    return render(request, 'cart/index.html', {'cart': cart, 'categories':categories})

#adding products to cart

def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product=product)
    
    return redirect('/')


#removing items from the cart
def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)

    return redirect('cart:index')