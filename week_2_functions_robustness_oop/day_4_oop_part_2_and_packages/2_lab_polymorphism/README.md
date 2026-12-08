# Lab: polymorphism

Individual work, about 45 minutes. Solutions are shared afterwards.

**Polymorphism** means that different classes have a method with the **same name**, but each class does it in its **own way**. The code that uses the objects does not need to know which kind of object it has: it just calls the method.

Open `main.py`. It already contains some classes. Do the TODOs from top to bottom and run the file after each part (▶ button, or `python main.py` in the terminal).

## Part A: animals
1. Create `Dog`, `Cat` and `Bird`, children of `Animal`. Each one only overrides `speak()` (`"Woof!"`, `"Meow!"`, `"Tweet!"`).
2. Add `__str__` to `Animal`. It must **return** `"<name> says <speak()>"`. Remember: `print(animal)` calls `__str__` for us.
3. Write `chorus(animals)`, which returns a list with one text per animal. Use a loop.

## Part B: notifications
1. Create `EmailNotification`, `SmsNotification` and `PushNotification`. Each has its own `__init__` (an address, a number or a device) and its own `send(message)` that **returns** a text.
2. Write `notify_all(notifications, message)`. It loops over a **mixed list** of notifications and returns the results. Notice that the loop does not need an `if` for each kind: that is polymorphism.
3. Call `send()` on a plain `Notification` inside `try/except` and print the error. What does `NotImplementedError` tell you?

## Part C: products
1. Add `__str__` to `Product`.
2. Create `ExpressProduct`, a child of `Product` with a shipping cost of 99 SEK.
3. Write `basket_total(basket)` that adds up `total_price()` for every product. It must work for all kinds of products.

## Bonus
Find the product with the lowest total price with `sorted(..., key=...)`.

## Expected output
```
--- Part A ---
Rex says Woof!
Tiger says Meow!
Tweety says Tweet!

--- Part B ---
Email to anna@example.com: Your order has shipped
SMS to 070-123 45 67: Your order has shipped
Push to Annas phone: Your order has shipped
Error: Child classes must write their own send()

--- Part C ---
Mouse: 348 SEK
E-book: 99 SEK
Headphones: 898 SEK
Basket total: 1345 SEK

--- Bonus ---
Cheapest: E-book: 99 SEK
```
