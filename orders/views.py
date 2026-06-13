from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import  transaction
from cart.cart import Cart
from .models import OrderItem, Order
from .forms import OrderCreateForm
from products.models import Product


@login_required()
def order(request):

    if request.method == 'POST':

        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        address = request.POST.get('address')
        city = request.POST.get('city')

        if not all([first_name,last_name,email,city,address]):
            messages.error(request, 'All field are not filled!!')
            return redirect('orders:order')
        
        if not request.user.is_authenticated:
            messages.error(request, 'User not Logged in')
            return redirect('orders:order')
        print(first_name, last_name,email,city,address)
        cart = Cart(request)


        if not cart:
            messages.error(request, 'Cart is empty!!')
            return redirect('orders:order')

        with transaction.atomic():

           
            for items in cart.items():
                print(items)
                product = items['product']
                quantity = items['quantity']

                print(product)

                if product.stock < quantity:
                    messages.error(request, 'Product out of stock')
                    return redirect('orders:order')
                
                order = Order.objects.create(
                user = request.user,
                first_name = first_name,
                last_name = last_name,
                email = email,
                address = address,
                city = city,
                

                )
                
                

                product.stock -= quantity
                product.save()

                OrderItem.objects.create(
                    order = order,
                    product = product,
                    price = product.price,
                    quantity = quantity
                    
                )
                


            order.save()
            cart.clear()


        messages.success(request, f"Order{order.id} created")
        return redirect('orders:order')




        
    else:
        form = OrderCreateForm()
        return render(request, 'orders/orders2.html', {'form':form})






