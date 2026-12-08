"""Lab: polymorphism (SOLUTION)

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

    def __str__(self):
        return f"{self.name} says {self.speak()}"


class Dog(Animal):
    def speak(self):
        return "Woof!"


class Cat(Animal):
    def speak(self):
        return "Meow!"


class Bird(Animal):
    def speak(self):
        return "Tweet!"


def chorus(animals):
    """Return a list with the text of every animal, for example 'Rex says Woof!'."""
    lines = []
    for animal in animals:
        lines.append(str(animal))
    return lines


# -----------------------------------------------------------------------------
# Part B: notifications
# -----------------------------------------------------------------------------
class Notification:
    def send(self, message):
        raise NotImplementedError("Child classes must write their own send()")


class EmailNotification(Notification):
    def __init__(self, address):
        self.address = address

    def send(self, message):
        return f"Email to {self.address}: {message}"


class SmsNotification(Notification):
    def __init__(self, number):
        self.number = number

    def send(self, message):
        return f"SMS to {self.number}: {message}"


class PushNotification(Notification):
    def __init__(self, device):
        self.device = device

    def send(self, message):
        return f"Push to {self.device}: {message}"


def notify_all(notifications, message):
    """Send the message with every notification and return the list of results."""
    results = []
    for notification in notifications:
        results.append(notification.send(message))
    return results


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

    def __str__(self):
        return f"{self.name}: {self.total_price()} SEK"


class DigitalProduct(Product):
    def shipping_cost(self):
        return 0


class ExpressProduct(Product):
    def shipping_cost(self):
        return 99


def basket_total(basket):
    """Return the sum of total_price() for every product in the basket."""
    total = 0
    for item in basket:
        total = total + item.total_price()
    return total


def get_total_price(product):
    return product.total_price()


def main():
    print("--- Part A ---")
    animals = [Dog("Rex"), Cat("Tiger"), Bird("Tweety")]
    for line in chorus(animals):
        print(line)

    print()
    print("--- Part B ---")
    notifications = [
        EmailNotification("anna@example.com"),
        SmsNotification("070-123 45 67"),
        PushNotification("Annas phone"),
    ]
    for result in notify_all(notifications, "Your order has shipped"):
        print(result)

    try:
        Notification().send("This will fail")
    except NotImplementedError as e:
        print("Error:", e)

    print()
    print("--- Part C ---")
    basket = [Product("Mouse", 299), DigitalProduct("E-book", 99), ExpressProduct("Headphones", 799)]
    for item in basket:
        print(item)
    print("Basket total:", basket_total(basket), "SEK")

    print()
    print("--- Bonus ---")
    cheapest = sorted(basket, key=get_total_price)[0]
    print("Cheapest:", cheapest)


if __name__ == "__main__":
    main()
