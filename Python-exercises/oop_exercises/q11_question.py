"""
QUESTION 11: The Handmade Marketplace

Derya sells digital art packs, handmade mugs, and fragile glass decor in
her online marketplace. She noticed that all products share some common
information, but not all of them behave the same way. Digital downloads
have no shipping cost, physical items do, and fragile items need extra
protective packaging.

She wants a product system that uses inheritance so the shared behavior
is written once, while each product type can customize what makes it
special.

Here's what Derya needs:

- A base Product class with: name, price, and stock.
- All products should have a sell(quantity=1) method that reduces stock
  if enough items are available. If not, it should warn the user.
- The base Product should have a shipping_cost() method that returns 0
  by default.
- All products should have final_price(quantity=1) that returns:
    price * quantity + shipping_cost()
- When printed, a product should look like:
    "[PhysicalProduct] Ceramic Mug - 280 TL (Stock: 12)"
- A DigitalProduct subclass with an extra file_size_mb attribute.
  Shipping cost is always 0.
- A PhysicalProduct subclass with an extra weight_kg attribute.
  Shipping cost should be weight_kg * 25
- A FragileProduct subclass that inherits from PhysicalProduct and adds
  packaging_fee. Its shipping cost should use the PhysicalProduct
  shipping cost PLUS the packaging fee.
- Write a function catalog_report(products) that takes a list of products
  and prints each product with its shipping cost and final price.

Create all the classes and demonstrate inheritance, method overriding,
and super().

Test with:
    p1 = DigitalProduct("Watercolor Brush Pack", 150, 50, 320)
    p2 = PhysicalProduct("Ceramic Mug", 280, 12, 0.8)
    p3 = FragileProduct("Glass Vase", 450, 5, 1.2, 60)

    catalog_report([p1, p2, p3])
    print(p2.final_price())   # should include shipping
    p3.sell(2)                # should work
    p3.sell(10)               # should warn: not enough stock
    print(p3)                 # stock should be updated

OOP Concepts: Inheritance, multilevel inheritance, method overriding, super(), polymorphism
"""
