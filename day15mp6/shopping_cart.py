import logging

# Configure logging
logging.basicConfig(filename="errors.log",
                    level=logging.ERROR,
                    format="%(asctime)s - %(levelname)s - %(message)s")

# Custom exception
class ProductExistsError(Exception):
    """Raised when the product already exists in the cart."""
    pass

class ShoppingCart:
    def __init__(self):
        self.cart = {}

    def add_product(self, name, price):
        try:
            if name in self.cart:
                raise ProductExistsError(f"❌ Product '{name}' already exists.")
            if not isinstance(price, (int, float)):
                raise ValueError("❌ Price must be a number.")
            if price <= 0:
                raise ValueError("❌ Price must be positive.")

            self.cart[name] = price
            print(f"✅ Added {name} - ₹{price}")

        except (ValueError, ProductExistsError) as e:
            logging.error(str(e))
            print(e)

        finally:
            self.display_total()

    def display_total(self):
        total = sum(self.cart.values())
        print(f"💰 Current Total: ₹{total}\n")

# ---------- Main Program ----------
if __name__ == "__main__":
    cart = ShoppingCart()
    while True:
        print("1. Add Product  2. View Cart  3. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter product name: ").strip()
            try:
                price = float(input("Enter product price: ").strip())
            except ValueError:
                print("❌ Invalid price input! Must be a number.")
                logging.error("Invalid price input.")
                continue

            cart.add_product(name, price)

        elif choice == "2":
            print("🛒 Shopping Cart:", cart.cart)
            cart.display_total()

        elif choice == "3":
            print("👋 Exiting Shopping Cart...")
            break

        else:
            print("❌ Invalid choice! Try again.")
