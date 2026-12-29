from product import Product
from product_manager import ProductManager

def main():
    manager = ProductManager()
    
    # Adding products
    p1 = Product("Laptop", 1000, 5)
    p2 = Product("Smartphone", 800, 10)
    p3 = Product("TV", 500, 3)

    manager.add_product(p1)
    manager.add_product(p2)
    manager.add_product(p3)

    print("List of products:")
    manager.display_products()
    
    print(f"\nTotal value of all products: {manager.total_value():.2f}")
    
    
if __name__ == "__main__":
    main()  
    