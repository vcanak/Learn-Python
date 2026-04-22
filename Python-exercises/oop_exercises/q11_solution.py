"""
SOLUTION 11: The Handmade Marketplace

Why we need inheritance:
- Many product types share the same core behavior: they all have a name,
  price, stock, and can be sold.
- If we rewrite that logic in every class, the code becomes repetitive and
  harder to maintain.

Purpose of this exercise:
- Show how a parent class can hold shared behavior while child classes
  customize only what is different, such as shipping rules.

Simple analogy:
- Think of a family recipe book. Every dessert follows the same basic
  kitchen rules, but each dessert adds its own ingredients and steps.

Three different approaches demonstrated.
"""

# ============================================================
# APPROACH 1: Classic inheritance with direct overrides
# ============================================================
# Why this approach:
# This is the most direct way to learn inheritance. We put shared behavior
# in ProductV1, then let each child class replace only the shipping logic.
# Analogy: one store policy for all items, but different delivery handling
# for digital files, regular packages, and fragile boxes.
class ProductV1:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def sell(self, quantity=1):
        if quantity <= 0:
            print("Quantity must be positive!")
            return False
        if quantity > self.stock:
            print(f"Not enough stock for {self.name}! Available: {self.stock}")
            return False
        self.stock -= quantity
        print(f"Sold {quantity} x {self.name}. Remaining stock: {self.stock}")
        return True

    def shipping_cost(self):
        return 0

    def final_price(self, quantity=1):
        return self.price * quantity + self.shipping_cost()

    def __str__(self):
        return f"[{type(self).__name__}] {self.name} - {self.price} TL (Stock: {self.stock})"


class DigitalProductV1(ProductV1):
    def __init__(self, name, price, stock, file_size_mb):
        super().__init__(name, price, stock)
        self.file_size_mb = file_size_mb


class PhysicalProductV1(ProductV1):
    def __init__(self, name, price, stock, weight_kg):
        super().__init__(name, price, stock)
        self.weight_kg = weight_kg

    def shipping_cost(self):
        return self.weight_kg * 25


class FragileProductV1(PhysicalProductV1):
    def __init__(self, name, price, stock, weight_kg, packaging_fee):
        super().__init__(name, price, stock, weight_kg)
        self.packaging_fee = packaging_fee

    def shipping_cost(self):
        return super().shipping_cost() + self.packaging_fee


def catalog_report_v1(products):
    print("=" * 50)
    print("CATALOG REPORT")
    print("=" * 50)
    for product in products:
        print(product)
        print(f"  Shipping cost: {product.shipping_cost():.2f} TL")
        print(f"  Final price: {product.final_price():.2f} TL")
        print()


# ============================================================
# APPROACH 2: Using class labels and helper methods
# ============================================================
# Why this approach:
# After learning the basic idea, we separate formatting into helper methods.
# This keeps the parent class readable and gives child classes one small
# place to describe what makes them unique.
# Analogy: the same product label template is used in the store, but each
# department adds its own extra note under the label.
class ProductV2:
    product_label = "Product"

    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def sell(self, quantity=1):
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        if quantity > self.stock:
            raise ValueError(f"Not enough stock for {self.name}.")
        self.stock -= quantity

    def shipping_cost(self):
        return 0

    def final_price(self, quantity=1):
        return self.price * quantity + self.shipping_cost()

    def _extra_details(self):
        return ""

    def __str__(self):
        base = f"[{self.product_label}] {self.name} - {self.price} TL (Stock: {self.stock})"
        extra = self._extra_details()
        return f"{base} - {extra}" if extra else base


class DigitalProductV2(ProductV2):
    product_label = "DigitalProduct"

    def __init__(self, name, price, stock, file_size_mb):
        super().__init__(name, price, stock)
        self.file_size_mb = file_size_mb

    def _extra_details(self):
        return f"File Size: {self.file_size_mb}MB"


class PhysicalProductV2(ProductV2):
    product_label = "PhysicalProduct"

    def __init__(self, name, price, stock, weight_kg):
        super().__init__(name, price, stock)
        self.weight_kg = weight_kg

    def shipping_cost(self):
        return self.weight_kg * 25

    def _extra_details(self):
        return f"Weight: {self.weight_kg}kg"


class FragileProductV2(PhysicalProductV2):
    product_label = "FragileProduct"

    def __init__(self, name, price, stock, weight_kg, packaging_fee):
        super().__init__(name, price, stock, weight_kg)
        self.packaging_fee = packaging_fee

    def shipping_cost(self):
        return super().shipping_cost() + self.packaging_fee

    def _extra_details(self):
        return f"Weight: {self.weight_kg}kg, Packaging Fee: {self.packaging_fee} TL"


def catalog_report_v2(products):
    print("=" * 50)
    print("CATALOG REPORT")
    print("=" * 50)
    for product in products:
        print(product)
        print(f"  Shipping cost: {product.shipping_cost():.2f} TL")
        print(f"  Final price: {product.final_price():.2f} TL")
        print()


# ============================================================
# APPROACH 3: Introducing an intermediate shippable class
# ============================================================
# Why this approach:
# Sometimes one parent class is not enough. Here we introduce an
# intermediate ShippableProductV3 class to model "things that can be
# physically shipped" before we specialize further.
# Analogy: a family tree where "Shippable Product" sits between the general
# product category and special cases like fragile products.
class ProductV3:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def sell(self, quantity=1):
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        if quantity > self.stock:
            raise ValueError(f"Only {self.stock} item(s) left for {self.name}.")
        self.stock -= quantity

    def shipping_cost(self):
        return 0

    def final_price(self, quantity=1):
        return self.price * quantity + self.shipping_cost()

    def inventory_value(self):
        return self.price * self.stock

    def __str__(self):
        return f"[{type(self).__name__}] {self.name} - {self.price} TL (Stock: {self.stock})"


class DigitalProductV3(ProductV3):
    def __init__(self, name, price, stock, file_size_mb):
        super().__init__(name, price, stock)
        self.file_size_mb = file_size_mb


class ShippableProductV3(ProductV3):
    def __init__(self, name, price, stock, weight_kg):
        super().__init__(name, price, stock)
        self.weight_kg = weight_kg

    def shipping_cost(self):
        return self.weight_kg * 25


class PhysicalProductV3(ShippableProductV3):
    pass


class FragileProductV3(PhysicalProductV3):
    def __init__(self, name, price, stock, weight_kg, packaging_fee):
        super().__init__(name, price, stock, weight_kg)
        self.packaging_fee = packaging_fee

    def shipping_cost(self):
        return super().shipping_cost() + self.packaging_fee


def catalog_report_v3(products):
    print("=" * 50)
    print("CATALOG REPORT")
    print("=" * 50)
    for product in products:
        print(product)
        print(f"  Shipping cost: {product.shipping_cost():.2f} TL")
        print(f"  Final price: {product.final_price():.2f} TL")
        print(f"  Inventory value: {product.inventory_value():.2f} TL")
        print()


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Classic Inheritance ===")
    p1 = DigitalProductV1("Watercolor Brush Pack", 150, 50, 320)
    p2 = PhysicalProductV1("Ceramic Mug", 280, 12, 0.8)
    p3 = FragileProductV1("Glass Vase", 450, 5, 1.2, 60)
    catalog_report_v1([p1, p2, p3])
    print(f"Physical product final price: {p2.final_price():.2f} TL")
    p3.sell(2)
    p3.sell(10)
    print(p3)

    print("\n=== Approach 2: Labels + Helper Methods ===")
    p4 = DigitalProductV2("Sticker Bundle", 90, 100, 45)
    p5 = PhysicalProductV2("Notebook", 120, 20, 0.4)
    p6 = FragileProductV2("Ceramic Plate", 300, 8, 1.0, 40)
    catalog_report_v2([p4, p5, p6])
    try:
        p6.sell(50)
    except ValueError as e:
        print(f"Error caught: {e}")

    print("\n=== Approach 3: Intermediate Shippable Class ===")
    p7 = DigitalProductV3("Font Collection", 210, 35, 120)
    p8 = PhysicalProductV3("Desk Lamp", 650, 7, 2.5)
    p9 = FragileProductV3("Glass Bowl", 520, 4, 1.4, 55)
    catalog_report_v3([p7, p8, p9])
    p9.sell(1)
    print(f"Updated inventory value for {p9.name}: {p9.inventory_value():.2f} TL")
