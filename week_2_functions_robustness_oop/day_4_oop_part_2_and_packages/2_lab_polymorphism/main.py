"""Lab: polymorphism. Read README.md first.

Run this file with the ▶ button, or in the terminal (from this folder): python main.py
"""


# -----------------------------------------------------------------------------
# Part A: animals
# -----------------------------------------------------------------------------
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    # TODO A2: add a __str__ method that returns f"{self.name} says {self.speak()}"


# TODO A1: create the classes Dog ("Woof!"), Cat ("Meow!") and Bird ("Tweet!")
#          Each one is a child of Animal and only overrides speak()


def chorus(animals):
    """Return a list with the text of every animal, for example 'Rex says Woof!'."""
    # TODO A3
    pass


# -----------------------------------------------------------------------------
# Part B: notifications
# -----------------------------------------------------------------------------
class Notification:
    def send(self, message):
        raise NotImplementedError("Child classes must write their own send()")


# TODO B1: create EmailNotification(address), SmsNotification(number) and
#          PushNotification(device). Each is a child of Notification, has its own
#          __init__ and its own send(message), which RETURNS a text:
#              "Email to anna@example.com: <message>"
#              "SMS to 070-123 45 67: <message>"
#              "Push to Annas phone: <message>"


def notify_all(notifications, message):
    """Send the message with every notification and return the list of results."""
    # TODO B2
    pass


# -----------------------------------------------------------------------------
# Part C: products with different shipping costs
# -----------------------------------------------------------------------------
class Product:
    def __init__(self, name, unit_price):
        self.name = name
        self.unit_price = unit_price

    def shipping_cost(self):
        return 49

    def total_price(self):
        return self.unit_price + self.shipping_cost()

    # TODO C1: add a __str__ method that returns f"{self.name}: {self.total_price()} SEK"


class DigitalProduct(Product):
    def shipping_cost(self):
        return 0


# TODO C2: create ExpressProduct(Product) with a shipping cost of 99 SEK


def basket_total(basket):
    """Return the sum of total_price() for every product in the basket."""
    # TODO C3
    pass


def main():
    print("--- Part A ---")
    # TODO: create a list with Dog("Rex"), Cat("Tiger") and Bird("Tweety"),
    #       and print every line that chorus() returns

    print()
    print("--- Part B ---")
    # TODO: create one notification of each kind, call notify_all() with the message
    #       "Your order has shipped" and print every result
    # TODO B3: call Notification().send("This will fail") inside try/except
    #          and print the error message

    print()
    print("--- Part C ---")
    # TODO: create a basket with Product("Mouse", 299), DigitalProduct("E-book", 99)
    #       and ExpressProduct("Headphones", 799). Print every item, then print
    #       "Basket total:" followed by basket_total(basket) and "SEK"

    print()
    print("--- Bonus ---")
    # TODO: find the product with the lowest total_price() and print it
    #       Hint: sorted(basket, key=...) with a small helper function, as in OOP part 1


if __name__ == "__main__":
    main()
