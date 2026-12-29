# Online Sales Analysis 

A Python console project for managing products, inventory value, and a shopping cart.

## Project structure 
-'product.py' - defines the 'Product' class (name, price, quantity).
-'product_manager.py' - defines the 'ProductManager' class for adding, removing, displaying products and calculating total inventory value.
-'cart.py' - defines the 'Cart' class with 'cart_items', 'add_product', 'calculate_total' and 'display_cart'.
-'main.py' - runs the sample workflow with products and the shopping cart.
-'config.json' - local sample configuration (ignored via '.gitignore').

## Features 
- Add and remove products in the inventory.
- Display products and compute total inventory value.
- Add items to the cart, display cart contents and calculate total cart value.
- Ignore sensitive/local files ('config.json', screenshots, '__pycache__', '*.pyc') using '.gitignore'.
