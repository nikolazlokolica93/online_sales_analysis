class Product:
    def __init__(self, name:str, price:float, quantity:int):
        self.name = name
        self.price = price
        self.quantity = quantity
        
    def display_info(self) -> str:
        return (f"Product: {self.name}, price: {self.price}, quantity: {self.quantity}.")
    
    def update_quantity(self, amount:int):
        new_quantity = self.quantity + amount
        if new_quantity < 0:
            raise ValueError("Quantity cannot be negative.")    
        self.quantity = new_quantity
        
        
        
        