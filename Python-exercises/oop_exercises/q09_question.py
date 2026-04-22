"""
QUESTION 9: The Food Delivery App

Aylin is building a prototype for a food delivery app. Orders come in
fast and she needs a clean, concise way to represent menu items and
orders without writing tons of boilerplate code. She heard about
Python's dataclasses and wants to try them out.

Here's what Aylin needs:

- A MenuItem dataclass with: name (str), price (float), category (str),
  is_vegetarian (bool, default False).
  Two menu items are equal if they have the same name and category.
  Menu items should be sortable by price.
- An Order dataclass with: order_id (int), customer_name (str),
  items (list of MenuItem, default empty list).
  After creation (__post_init__), it should calculate and store the
  total_price automatically.
  It should have:
    - add_item(item) method to add a MenuItem and recalculate total.
    - remove_item(item_name) to remove by name and recalculate.
    - summary() that returns a formatted string:
        "Order #1 for Aylin:
         - Adana Kebap: 120.00 TL
         - Ayran: 10.00 TL
         Total: 130.00 TL"
- A frozen (immutable) dataclass called Coupon with: code (str),
  discount_percent (float). Once created, it cannot be changed.

Create all three dataclasses.

Test with:
    item1 = MenuItem("Adana Kebap", 120.0, "Main", False)
    item2 = MenuItem("Mercimek Çorbası", 45.0, "Soup", True)
    item3 = MenuItem("Ayran", 10.0, "Drink", True)
    item4 = MenuItem("Künefe", 65.0, "Dessert", False)

    order = Order(1, "Aylin", [item1, item3])
    print(order.summary())

    order.add_item(item4)
    print(order.summary())

    order.remove_item("Ayran")
    print(order.summary())

    # Sorting menu items by price
    menu = [item1, item2, item3, item4]
    for item in sorted(menu):
        print(f"  {item.name}: {item.price} TL")

    # Frozen coupon
    coupon = Coupon("WELCOME10", 10.0)
    print(f"Coupon: {coupon.code} -> {coupon.discount_percent}% off")
    # coupon.code = "HACK"  # should raise FrozenInstanceError

OOP Concepts: dataclasses, __post_init__, field defaults, frozen, ordering
"""
