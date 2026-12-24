class Product:

    def __init__(self, product_id, name, price, stock):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock


class ShoppingCart:

    def __init__(self):
        self.cart = []

    # Add products

    def add_product(self, product, quantity):

        try:
            if quantity <= 0:
                raise ValueError("Invalid Quantity")

            elif quantity > product.stock:
                raise ValueError("Product is Out of Stock")

            else:
                self.cart.append([product, quantity])
                product.stock -= quantity
                print("Product Added Successfully!")

        except ValueError as e:
            print("Error:", e)

    # Remove products

    def remove_product(self, product_id):

        for item in self.cart:

            if item[0].product_id == product_id:

                item[0].stock += item[1]
                self.cart.remove(item)

                print("Product Removed Successfully!")
                return

        print("Product Not Found!")

    # Update product quantity

    def update_quantity(self, product_id, quantity):

        try:
            if quantity <= 0:
                raise ValueError("Invalid Quantity")

            for item in self.cart:

                if item[0].product_id == product_id:

                    available_stock = item[0].stock + item[1]

                    if quantity > available_stock:
                        raise ValueError("Insufficient Stock")

                    item[0].stock = available_stock - quantity
                    item[1] = quantity

                    print("Quantity Updated Successfully!")
                    return

            print("Product Not Found!")

        except ValueError as e:
            print("Error:", e)

    # Calculate total price

    def calculate_total(self):

        total = 0

        for item in self.cart:

            total += item[0].price * item[1]

        return total

    # Generate bill

    def generate_bill(self):

        if len(self.cart) == 0:
            print("Cart is Empty!")
            return

        print("\n========== SHOPPING BILL ==========")

        for item in self.cart:

            product = item[0]
            quantity = item[1]

            print(product.name, "x", quantity,
                  "=", product.price * quantity)

        total = self.calculate_total()

        print("----------------------------------")
        print("Total Amount: ₹", total)

        if total > 5000:

            discount = total * 10 / 100
            final_amount = total - discount

            print("Discount: ₹", discount)
            print("Final Amount: ₹", final_amount)

        else:

            print("No Discount Applied")
            print("Final Amount: ₹", total)


# Creating Products

p1 = Product(101, "Laptop", 45000, 5)
p2 = Product(102, "Mouse", 500, 20)
p3 = Product(103, "Keyboard", 1500, 10)
p4 = Product(104, "Headphones", 2000, 8)


# Creating Shopping Cart

cart = ShoppingCart()


# Adding Products

cart.add_product(p1, 1)
cart.add_product(p2, 2)
cart.add_product(p3, 1)


# Removing Product

cart.remove_product(102)


# Updating Quantity

cart.update_quantity(103, 2)


# Calculating Total

print("\nTotal Price: ₹", cart.calculate_total())


# Generating Bill

cart.generate_bill()