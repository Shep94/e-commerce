from django.shortcuts import render,redirect, get_object_or_404
from django.db.models import Sum 

from users.models import User
from products.models import Product
from orders.models import Order, OrderItem

def index(request):

    order = Order.objects.count()
    users = User.objects.count()
    

    context = {
        'order':order,
        'users': users,
    }

    return render(request, 'dashboard/index.html', context )

def orders(request):

    orders = Order.objects.all()

    return render(request, 'dashboard/orders.html', {'orders': orders})

def products(request):

    products = Product.objects.all()
    return render(request, 'dashboard/products.html', {'products':products})

def users(request):

    users = User.objects.all()

    return render(request, 'dashboard/users.html', {'users':users})

def order(request, pk):

    order = get_object_or_404(Order, pk=pk)
    orders = order.items.all()
    

    return render(request, 'dashboard/order.html', {'orders':orders})

from django.http import HttpResponse
from reportlab.pdfgen import canvas


def generate_invoice(request, pk):

    order = Order.objects.get(pk=pk)

    response = HttpResponse(content='application/pdf')
    response['Content-Disposition'] = f'attchement; filename=invoice{pk}.pdf'

    p = canvas.Canvas(response)

    #header

    p.setFont('Helvetica-Bold', 18)
    p.drawString(200,800,'Invoice')

    #info
    p.setFont('Helvetica', 20)
    p.drawString(200, 750, 'Order Info')


    p.drawString(50,720, f'Order Id: {order.id}')
    p.drawString(50,700, f'Customer: {order.user.username}')
    p.drawString(50,680, f'Status: {order.status}')
    p.drawString(50,655, f'Total Price: {order.paid}')

    p.drawString(200, 620, 'Products')

    #products

    y = 580

    for item in order.items.all():
        p.drawString(
            50,
            y,
            f'{item.product.name} * {item.quantity} = R {item.price}'
        )

        y -= 20

    p.save()

    return response

