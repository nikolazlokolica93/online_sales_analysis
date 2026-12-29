class Cart:
    def __init__(self):
        self.cart_items = []
        
    def add_product(self, product, quantity):
        self.cart_items.append((product, quantity))
        
    def calculate_total(self):
        total = 0
        for product, quantity in self.cart_items:
            total = total + (product.price * quantity)
        return total
    
    def display_cart(self):
        if len(self.cart_items) == 0:
            print("Cart is empty.")
            return
        
        for product, quantity in self.cart_items:
            print(f"{product.name} - quantity: {quantity}, price: {product.price})")
            