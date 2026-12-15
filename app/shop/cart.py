from decimal import Decimal
from django.conf import settings
from .models import Product

class Cart:
    def __init__(self, request):
        """
        Initialize the cart.
        """
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            # save an empty cart in the session
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def add(self, product, size, quantity=1, override_quantity=False):
        """
        Add a product to the cart or update its quantity.
        """
        item_id = f"{product.id}_{size}"
        if item_id not in self.cart:
            self.cart[item_id] = {
                'quantity': 0,
                'price': str(product.price),
                'size': size,
                'product_id': product.id
            }
        
        if override_quantity:
            self.cart[item_id]['quantity'] = quantity
        else:
            self.cart[item_id]['quantity'] += quantity
        self.save()

    def save(self):
        # mark the session as "modified" to make sure it gets saved
        self.session.modified = True

    def remove(self, product, size):
        """
        Remove a product and size combination from the cart.
        """
        item_id = f"{product.id}_{size}"
        if item_id in self.cart:
            del self.cart[item_id]
            self.save()

    def __iter__(self):
        """
        Iterate over the items in the cart and get the products
        from the database.
        """
        # Map item_id to product_id to fetch objects efficiently
        item_ids = self.cart.keys()
        product_ids = [item['product_id'] for item in self.cart.values()]
        
        products = Product.objects.filter(id__in=product_ids)
        product_map = {p.id: p for p in products}
        
        cart = self.cart.copy()
        for item_id, item in cart.items():
            product = product_map.get(item['product_id'])
            if product:
                item['product'] = product
                item['price'] = Decimal(item['price'])
                item['total_price'] = item['price'] * item['quantity']
                yield item
            else:
                # Clean up deleted products from session
                del self.cart[item_id]
                self.save()

    def __len__(self):
        """
        Count all items in the cart.
        """
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values())

    def clear(self):
        # remove cart from session
        if settings.CART_SESSION_ID in self.session:
            del self.session[settings.CART_SESSION_ID]
            self.save()
