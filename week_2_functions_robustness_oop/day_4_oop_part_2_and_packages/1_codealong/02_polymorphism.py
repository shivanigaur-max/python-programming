"""Topic 2: Polymorphism

Idea: "many forms". Different classes have a method with the SAME NAME, but each class
does it in its OWN way. The code that uses the objects does not need to know which kind
of object it has: it just calls the method.

(In 01_inheritance.py you already used it: item.total_price() worked for both a
Product and a DigitalProduct, and each one calculated its own shipping cost.)

This file also introduces a second special method, __str__ (the first one was __init__).

Run this file with the ▶ button, or in the terminal: python 02_polymorphism.py
"""


# -----------------------------------------------------------------------------
# Part 1: animals that all speak(), but in different ways
# -----------------------------------------------------------------------------
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


class Dog(Animal):
    def speak(self):
        return "Woof!"


class Cat(Animal):
    def speak(self):
        return "Meow!"


# -----------------------------------------------------------------------------
# Part 2: __str__ decides what print() shows for an object
# Without it, print(object) shows something like <__main__.Product object at 0x000...>
# __str__ must RETURN a text (like describe() does), and print() calls it for us.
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


class HeavyProduct(Product):
    def shipping_cost(self):
        return 149


def main():
    # Part 1: the same call, different results
    animals = [Dog("Rex"), Cat("Tiger"), Animal("Something")]
    for animal in animals:
        print(animal.name, "says", animal.speak())

    # Built-in functions are polymorphic too: len() works on many types
    print(len("hello"), len([1, 2, 3]), len({"a": 1}))

    # Part 2: print() uses __str__. Each class can have its own.
    basket = [Product("Mouse", 299), DigitalProduct("E-book", 99), HeavyProduct("Desk", 2490)]
    for item in basket:
        print(item)

    # The loop does not care what kind of product each item is.
    # It just calls total_price(), and each object does the right thing.
    total = 0
    for item in basket:
        total = total + item.total_price()
    print("Basket total:", total, "SEK")


# -----------------------------------------------------------------------------
# Your turn
# -----------------------------------------------------------------------------
# 1. Add a class Cow(Animal) that says "Moo!" and add a Cow to the list in main().
#    You do not need to change the loop. That is the point of polymorphism.
# 2. Add a __str__ method to Animal that returns f"{self.name} says {self.speak()}"
#    and change the loop to just print(animal).
# 3. Then continue with the lab in 2_lab_polymorphism/.

if __name__ == "__main__":
    main()
