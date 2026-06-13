from decimal import Decimal
from products.models import Product


class Cart:
    
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')

        if not cart:
            cart = self.session['cart'] = {}
        
        self.cart = cart

    def add(self, product, quantity =1, override=False):
        
        product_id = str(product.id)

        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity':0,
                'price': str(product.price)
            }

        if override:
            self.cart[product_id]['quantity'] = quantity
        else:
            self.cart[product_id]['quantity'] += quantity
        
        self.save()

    def save(self):
        self.session.modified = True

    def remove(self, product, quantity=0):
        product_id = str(product.id)
        if product_id in self.cart:

            if self.cart [product_id]['quantity']>1:
                self.cart[product_id]['quantity'] -= 1
            else:
                del self.cart[product_id]
            self.save()

    def __iter__(self):
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)

        for product in products:
            self.cart[str(product.id)]['product'] = product
        
        for item in self.cart.values():
            item['price'] = Decimal(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item

    def get_total_price(self):
        return sum(item['total_price'] for item in self)
    

    def items(self):
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)

        cart_items = []


        for product in products:

            data = self.cart.get(str(product.id))
            quantity = data['quantity']

            cart_items.append({
                'product':product,
                'quantity':quantity,
                'total_price': product.price * quantity
            })

        return cart_items



    def clear(self):
        self.session['cart'] = {}
        self.save()

    def __bool__(self):
        return len(self.cart) > 0