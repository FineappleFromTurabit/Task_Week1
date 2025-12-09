class Product:
    """
    Represents a product with name, price and stock quantity.
    """

    def __init__(self, name, price, quantity):
        """
        Initializes the product details.

        Args:
            name (str): Name of the product.
            price (float): Price of the product.
            quantity (int): Available stock quantity.
        """
        self.name = name
        self.price = price
        self.quantity = quantity

    def reduce_stock(self, amount):
        """
        Reduces the stock by the given amount.

        Args:
            amount (int): Quantity to reduce.

        Raises:
            ValueError: If amount is greater than available stock.
        """
        if amount > self.quantity:
            raise ValueError("not enough stock available")
        self.quantity -= amount

    def __str__(self):
        """
        Returns a readable string for the product.

        Returns:
            str: Product name, price, and remaining stock.
        """
        return f"{self.name} - {self.price} ({self.quantity} left)"


class CartItem:
    """
    Stores a product and the quantity added to the cart.
    """

    def __init__(self, product, quantity):
        """
        Initializes a cart item.

        Args:
            product (Product): The product added to cart.
            quantity (int): The quantity added.
        """
        self.product = product
        self.quantity = quantity

    def total_price(self):
        """
        Calculates total price of this cart item.

        Returns:
            float: Total price (product price * quantity).
        """
        return self.quantity * self.product.price


class Cart:
    """
    Represents a shopping cart containing multiple cart items.
    """

    def __init__(self):
        """
        Creates an empty cart.
        """
        self.items = []

    def add_product(self, product, quantity):
        """
        Adds a product to the cart.

        Args:
            product (Product): Product to be added.
            quantity (int): Quantity requested.

        Raises:
            ValueError: If requested quantity exceeds product stock.
        """
        if quantity > product.quantity:
            raise ValueError("Requested quantity is more then stock")
        self.items.append(CartItem(product, quantity))

    def get_total(self):
        """
        Calculates total cost of all cart items.

        Returns:
            float: Total price of the cart.
        """
        total_price = 0
        for item in self.items:
            total_price += item.total_price()
        return total_price

    def clear(self):
        """
        Clears all items from the cart.
        """
        self.items = []


class Order:
    """
    Represents an order created from the items in a cart.
    """

    def __init__(self, customer, cart_items):
        """
        Initializes an order.

        Args:
            customer (Customer): The customer placing the order.
            cart_items (list): List of CartItem objects.
        """
        self.customer = customer
        self.items = cart_items
        self.total_amount = 0

        for item in cart_items:
            self.total_amount += item.total_price()

    def process_order(self):
        """
        Processes the order by reducing product stock.

        Returns:
            str: Success message with total amount.
        """
        for item in self.items:
            item.product.reduce_stock(item.quantity)

        return f"Order placed successfully for {self.total_amount}"


class Customer:
    """
    Represents a customer with their shopping cart.
    """

    def __init__(self, name):
        """
        Initializes customer details.

        Args:
            name (str): Name of the customer.
        """
        self.name = name
        self.cart = Cart()

    def add_to_cart(self, product, quantity):
        """
        Adds a product to customer's cart.

        Args:
            product (Product): The product to add.
            quantity (int): Quantity of the product.
        """
        self.cart.add_product(product, quantity)

    def place_order(self):
        """
        Places an order using the items in the cart.

        Returns:
            str: Order message or "Cart is empty".
        """
        if not self.cart.items:
            return "Cart is empty"

        order = Order(self, self.cart.items)
        message = order.process_order()
        self.cart.clear()
        return message


# sample products
p1 = Product("Laptop", 60000, 5)
p2 = Product("Headphones", 2000, 20)

# sample customer
c1 = Customer("Smit")

try:
    c1.add_to_cart(p1, 1)
    c1.add_to_cart(p2, 200)  # this will fail
    print(c1.place_order())
except ValueError as e:
    print(e)
print(help(c1.add_to_cart))
print(p1)
print(p2)
