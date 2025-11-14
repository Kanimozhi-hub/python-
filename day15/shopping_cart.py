# Online Shopping Cart System with Exception Handling

# Custom Exception for Out of Stock
class OutOfStockError(Exception):
    def __init__(self, product):
        super().__init__(f"Sorry, '{product}' is out of stock!")

# Store with product names, prices, and available stock
store = {
    "Laptop": {"price": 60000, "stock": 5},
    "Headphones": {"price": 1500, "stock": 10},
    "Mouse": {"price": 700, "stock": 8},
    "Keyboard": {"price": 1200, "stock": 6},
    "Mobile": {"price": 30000, "stock": 4}
}

cart = {}

def show_products():
    print("\nAvailable Products:")
    print("-" * 40)
    for product, details in store.items():
        print(f"{product:15} - ₹{details['price']} (Stock: {details['stock']})")
    print("-" * 40)

def add_to_cart():
    try:
        product = input("Enter product name to add: ").title()
        if product not in store:
            raise KeyError("Invalid product selection! Product not found.")

        qty = int(input("Enter quantity: "))
        if qty <= 0:
            raise ValueError("Quantity must be greater than 0.")

        if qty > store[product]['stock']:
            raise OutOfStockError(product)

        # Add to cart
        cart[product] = cart.get(product, 0) + qty
        store[product]['stock'] -= qty
        print(f" Added {qty} x {product} to cart!")

    except KeyError as e:
        print(" ", e)
    except ValueError as e:
        print(" Invalid input:", e)
    except OutOfStockError as e:
        print(" ", e)

def remove_from_cart():
    try:
        product = input("Enter product name to remove: ").title()
        if product not in cart:
            raise KeyError("Product not found in your cart.")
        
        qty = int(input("Enter quantity to remove: "))
        if qty <= 0:
            raise ValueError("Quantity must be greater than 0.")
        if qty > cart[product]:
            raise ValueError("You don't have that many items in your cart.")
        
        cart[product] -= qty
        store[product]['stock'] += qty
        if cart[product] == 0:
            del cart[product]
        print(f" Removed {qty} x {product} from cart.")

    except KeyError as e:
        print(" ", e)
    except ValueError as e:
        print(" ", e)

def view_cart():
    if not cart:
        print("\n Your cart is empty!")
    else:
        print("\nYour Cart:")
        print("-" * 40)
        total = 0
        for product, qty in cart.items():
            price = store[product]['price']
            print(f"{product:15} x {qty} = ₹{price * qty}")
            total += price * qty
        print("-" * 40)
        print(f"Total Amount: ₹{total}")

def checkout():
    if not cart:
        print("\n Cart is empty! Add products before checkout.")
        return

    view_cart()
    total = sum(store[p]['price'] * q for p, q in cart.items())

    try:
        payment = float(input("Enter payment amount: ₹"))
        if payment < total:
            raise ValueError("Insufficient payment amount.")
        print(f" Payment successful! Change returned: ₹{payment - total:.2f}")
        print(" Thank you for shopping with us!")
        cart.clear()
    except ValueError as e:
        print("", e)

# Main Menu
while True:
    print("\n===== ONLINE SHOPPING CART MENU =====")
    print("1. Show Products")
    print("2. Add to Cart")
    print("3. Remove from Cart")
    print("4. View Cart")
    print("5. Checkout")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        show_products()
    elif choice == '2':
        add_to_cart()
    elif choice == '3':
        remove_from_cart()
    elif choice == '4':
        view_cart()
    elif choice == '5':
        checkout()
    elif choice == '6':
        print(" Exiting... Thank you for visiting!")
        break
    else:
        print(" Invalid choice! Please select between 1-6.")
