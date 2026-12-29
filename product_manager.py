from product import Product
import product

class ProductManager:
    def __init__(self):
        self.products = []
        
    def add_product(self, product: Product):
        self.products.append(product)
        
    def display_products(self):
        if not self.products:
            print("No products available.")
            return 
        for product in self.products:
            print(product.display_info())
            
    def total_value(self) -> float:
        return sum(product.price * product.quantity for product in self.products)
    
    def remove_product_by_name(self, name: str):
        new_list = []
        
        for product in self.products:
            if product.name != name:
                new_list.append(product)
        self.products = new_list