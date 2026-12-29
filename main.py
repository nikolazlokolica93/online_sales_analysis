from product import Product
from product_manager import ProductManager
from cart import Cart

def main():
    manager = ProductManager()
    
    # Adding products
    p1 = Product("Speakers", 100, 2)
    p2 = Product("Microphone", 80, 1)
    p3 = Product("Monitor", 50, 5)

    manager.add_product(p1)
    manager.add_product(p2)
    manager.add_product(p3)

    cart = Cart()
    cart.add_product(p1, 1)
    cart.add_product(p2, 1)
    cart.add_product(p3, 1)
    print("\nCart contents:")
    cart.display_cart()
    print(f"Total cart value: {cart.calculate_total():.2f}")

if __name__ == "__main__":
    main()  
    