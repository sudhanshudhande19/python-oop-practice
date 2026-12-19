# Q04. Class Method and Static Method

# Create a Product class.

# Steps:

    # Create a class variable to count products.
    # Use @classmethod to display the product count.
    # Use @staticmethod to validate a product price.
    # Create multiple product objects.
    # Check whether the product count updates correctly.

# ----------------------------------------------------------------------------------------------------

class Product:
    product_count = 0

    def __init__(self, name, price):
        if not Product.validate_price(price):
            raise ValueError("Price must be greater than 0")

        self.name = name
        self.price = price

        Product.product_count += 1

    # Class Method
    @classmethod
    def display_count(cls):
        print(f"Total Products: {cls.product_count}")

    # Static Method
    @staticmethod
    def validate_price(price):
        return price > 0


# Creating objects
p1 = Product("Laptop", 50000)
p2 = Product("Mobile", 20000)
p3 = Product("Keyboard", 1500)

# Display product count
Product.display_count()

# Validate prices
print(Product.validate_price(1000))
print(Product.validate_price(-500))

# Create another product
p4 = Product("Mouse", 800)

Product.display_count()