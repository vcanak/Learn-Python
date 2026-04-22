"""
SOLUTION 9: The Food Delivery App
Three different approaches demonstrated.
"""
from dataclasses import dataclass, field
from functools import total_ordering

# ============================================================
# APPROACH 1: Pure dataclasses
# ============================================================
@dataclass(order=True)
class MenuItemV1:
    name: str = field(compare=False)
    price: float
    category: str = field(compare=False)
    is_vegetarian: bool = field(default=False, compare=False)

    def __eq__(self, other):
        if not isinstance(other, MenuItemV1):
            return NotImplemented
        return self.name == other.name and self.category == other.category

    def __hash__(self):
        return hash((self.name, self.category))


@dataclass
class OrderV1:
    order_id: int
    customer_name: str
    items: list = field(default_factory=list)
    total_price: float = field(init=False, default=0.0)

    def __post_init__(self):
        self._recalculate()

    def _recalculate(self):
        self.total_price = sum(item.price for item in self.items)

    def add_item(self, item):
        self.items.append(item)
        self._recalculate()

    def remove_item(self, item_name):
        self.items = [i for i in self.items if i.name != item_name]
        self._recalculate()

    def summary(self):
        lines = [f"Order #{self.order_id} for {self.customer_name}:"]
        for item in self.items:
            lines.append(f"  - {item.name}: {item.price:.2f} TL")
        lines.append(f"  Total: {self.total_price:.2f} TL")
        return "\n".join(lines)


@dataclass(frozen=True)
class CouponV1:
    code: str
    discount_percent: float


# ============================================================
# APPROACH 2: Traditional classes (no dataclass) for comparison
# ============================================================
@total_ordering
class MenuItemV2:
    def __init__(self, name, price, category, is_vegetarian=False):
        self.name = name
        self.price = price
        self.category = category
        self.is_vegetarian = is_vegetarian

    def __eq__(self, other):
        if not isinstance(other, MenuItemV2):
            return NotImplemented
        return self.name == other.name and self.category == other.category

    def __lt__(self, other):
        if not isinstance(other, MenuItemV2):
            return NotImplemented
        return self.price < other.price

    def __hash__(self):
        return hash((self.name, self.category))

    def __repr__(self):
        return f"MenuItem('{self.name}', {self.price}, '{self.category}')"


class OrderV2:
    def __init__(self, order_id, customer_name, items=None):
        self.order_id = order_id
        self.customer_name = customer_name
        self.items = list(items) if items else []
        self.total_price = sum(i.price for i in self.items)

    def add_item(self, item):
        self.items.append(item)
        self.total_price += item.price

    def remove_item(self, item_name):
        for i, item in enumerate(self.items):
            if item.name == item_name:
                self.total_price -= item.price
                del self.items[i]
                return True
        return False

    def summary(self):
        lines = [f"Order #{self.order_id} for {self.customer_name}:"]
        for item in self.items:
            lines.append(f"  - {item.name}: {item.price:.2f} TL")
        lines.append(f"  Total: {self.total_price:.2f} TL")
        return "\n".join(lines)


class CouponV2:
    __slots__ = ("code", "discount_percent")

    def __init__(self, code, discount_percent):
        object.__setattr__(self, "code", code)
        object.__setattr__(self, "discount_percent", discount_percent)

    def __setattr__(self, name, value):
        raise AttributeError("Coupon is immutable!")

    def __repr__(self):
        return f"Coupon('{self.code}', {self.discount_percent})"


# ============================================================
# APPROACH 3: Dataclass with discount application and receipt
# ============================================================
@dataclass(order=True)
class MenuItemV3:
    name: str = field(compare=False)
    price: float
    category: str = field(compare=False)
    is_vegetarian: bool = field(default=False, compare=False, repr=False)


@dataclass(frozen=True)
class CouponV3:
    code: str
    discount_percent: float

    def apply(self, total):
        discount = total * (self.discount_percent / 100)
        return total - discount


@dataclass
class OrderV3:
    order_id: int
    customer_name: str
    items: list = field(default_factory=list)
    coupon: CouponV3 = field(default=None)
    total_price: float = field(init=False, default=0.0)

    def __post_init__(self):
        self._recalculate()

    def _recalculate(self):
        subtotal = sum(item.price for item in self.items)
        if self.coupon:
            self.total_price = self.coupon.apply(subtotal)
        else:
            self.total_price = subtotal

    def add_item(self, item):
        self.items.append(item)
        self._recalculate()

    def remove_item(self, item_name):
        self.items = [i for i in self.items if i.name != item_name]
        self._recalculate()

    def apply_coupon(self, coupon):
        self.coupon = coupon
        self._recalculate()

    def summary(self):
        lines = [f"Order #{self.order_id} for {self.customer_name}:"]
        subtotal = sum(item.price for item in self.items)
        for item in self.items:
            veg = " (V)" if item.is_vegetarian else ""
            lines.append(f"  - {item.name}{veg}: {item.price:.2f} TL")
        if self.coupon:
            lines.append(f"  Subtotal: {subtotal:.2f} TL")
            lines.append(f"  Coupon ({self.coupon.code}): -{self.coupon.discount_percent}%")
        lines.append(f"  Total: {self.total_price:.2f} TL")
        return "\n".join(lines)


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Pure Dataclasses ===")
    item1 = MenuItemV1("Adana Kebap", 120.0, "Main")
    item2 = MenuItemV1("Mercimek Çorbası", 45.0, "Soup", True)
    item3 = MenuItemV1("Ayran", 10.0, "Drink", True)
    item4 = MenuItemV1("Künefe", 65.0, "Dessert")

    order1 = OrderV1(1, "Aylin", [item1, item3])
    print(order1.summary())
    order1.add_item(item4)
    print(order1.summary())
    order1.remove_item("Ayran")
    print(order1.summary())

    print("\nSorted menu:")
    for item in sorted([item1, item2, item3, item4]):
        print(f"  {item.name}: {item.price} TL")

    coupon1 = CouponV1("WELCOME10", 10.0)
    print(f"\nCoupon: {coupon1}")
    try:
        coupon1.code = "HACK"
    except Exception as e:
        print(f"Cannot modify frozen: {e}")

    print("\n=== Approach 2: Traditional Classes ===")
    m1 = MenuItemV2("Lahmacun", 35.0, "Main")
    m2 = MenuItemV2("Şalgam", 8.0, "Drink")
    order2 = OrderV2(2, "Kaan", [m1, m2])
    print(order2.summary())

    coupon2 = CouponV2("SAVE20", 20.0)
    print(f"Coupon: {coupon2}")
    try:
        coupon2.code = "HACK"
    except AttributeError as e:
        print(f"Immutable: {e}")

    print("\n=== Approach 3: Dataclass with Coupon System ===")
    i1 = MenuItemV3("İskender", 150.0, "Main")
    i2 = MenuItemV3("Baklava", 80.0, "Dessert")
    i3 = MenuItemV3("Çay", 5.0, "Drink")

    order3 = OrderV3(3, "Deniz", [i1, i2, i3])
    print(order3.summary())

    discount = CouponV3("FEAST15", 15.0)
    order3.apply_coupon(discount)
    print(order3.summary())
