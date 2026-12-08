"""Topic 1: Inheritance (light)

Idea: a child class gets everything from its parent class, and only changes what is different.
Use it only when the child IS A kind of the parent: a digital product IS A product.

How this file is organised (we do the same in every file we run):
1. first the DEFINITIONS (classes and functions)
2. then a function main() with the code that should run
3. at the bottom, main() is called inside  if __name__ == "__main__":
   (see the explanation in 03_importing/main.py and in the README)

Run this file with the ▶ button, or in the terminal: python 01_inheritance.py
"""


class Product:
    def __init__(self, name, unit_price):
        self.name = name
        self.unit_price = unit_price

    def shipping_cost(self):
        return 49

    def total_price(self):
        return self.unit_price + self.shipping_cost()

    def describe(self):
        return f"{self.name}: {self.unit_price} SEK + {self.shipping_cost()} SEK shipping = {self.total_price()} SEK"


class DigitalProduct(Product):              # DigitalProduct IS A Product
    def shipping_cost(self):                # override: there is nothing to ship
        return 0


def main():
    book = Product("Paper book", 199)
    ebook = DigitalProduct("E-book", 99)

    print(book.describe())
    print(ebook.describe())

    # DigitalProduct got __init__, total_price() and describe() from Product for free.
    # It only changed shipping_cost(). describe() automatically uses the right version.

    # The same code works for both kinds of product
    basket = [book, ebook, Product("Mouse", 299)]
    total = 0
    for item in basket:
        total = total + item.total_price()
    print("Basket total:", total, "SEK")


# -----------------------------------------------------------------------------
# Good to know
# -----------------------------------------------------------------------------
# A child can also inherit from a child (multilevel):   class A(B), class B(C)
# Many children can share one parent (hierarchical):    class A(Product), class B(Product)
# We use the second kind in this course. Python also allows several parents at once
# (multiple inheritance), but you will rarely need it.


# -----------------------------------------------------------------------------
# Your turn
# -----------------------------------------------------------------------------
# 1. Create a class HeavyProduct(Product) with a shipping cost of 149 SEK.
# 2. In main(): add a heavy product (for example a desk, 2490 SEK) to the basket
#    and print the new total.

if __name__ == "__main__":
    main()
