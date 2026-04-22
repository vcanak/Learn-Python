"""
SOLUTION 5: The Architecture Firm
Three different approaches demonstrated.
"""
from abc import ABC, abstractmethod
from math import pi, sqrt


# ============================================================
# APPROACH 1: Classic ABC
# ============================================================
class ShapeV1(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


class CircleV1(ShapeV1):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return pi * self.radius ** 2

    def perimeter(self):
        return 2 * pi * self.radius

    def __str__(self):
        return f"Circle(radius={self.radius})"


class RectangleV1(ShapeV1):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"


class TriangleV1(ShapeV1):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        return sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self):
        return self.a + self.b + self.c

    def __str__(self):
        return f"Triangle(a={self.a}, b={self.b}, c={self.c})"


def total_area_v1(shapes):
    return sum(shape.area() for shape in shapes)


# ============================================================
# APPROACH 2: ABC with validation in __init_subclass__
# ============================================================
class ShapeV2(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def describe(self):
        return (
            f"{self} -> Area: {self.area():.2f}, "
            f"Perimeter: {self.perimeter():.2f}"
        )

    def __eq__(self, other):
        if not isinstance(other, ShapeV2):
            return NotImplemented
        return abs(self.area() - other.area()) < 1e-9

    def __lt__(self, other):
        if not isinstance(other, ShapeV2):
            return NotImplemented
        return self.area() < other.area()


class CircleV2(ShapeV2):
    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Radius must be positive.")
        self.radius = radius

    def area(self):
        return pi * self.radius ** 2

    def perimeter(self):
        return 2 * pi * self.radius

    def __str__(self):
        return f"Circle(radius={self.radius})"


class RectangleV2(ShapeV2):
    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive.")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"


class TriangleV2(ShapeV2):
    def __init__(self, a, b, c):
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Invalid triangle sides!")
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        return sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self):
        return self.a + self.b + self.c

    def __str__(self):
        return f"Triangle(a={self.a}, b={self.b}, c={self.c})"


def total_area_v2(shapes):
    return sum(shape.area() for shape in shapes)


# ============================================================
# APPROACH 3: Without ABC — using duck typing and NotImplementedError
# ============================================================
class ShapeV3:
    def area(self):
        raise NotImplementedError("Subclasses must implement area()")

    def perimeter(self):
        raise NotImplementedError("Subclasses must implement perimeter()")


class CircleV3(ShapeV3):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return pi * self.radius ** 2

    def perimeter(self):
        return 2 * pi * self.radius

    def __str__(self):
        return f"Circle(radius={self.radius})"


class RectangleV3(ShapeV3):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"


class TriangleV3(ShapeV3):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        return sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self):
        return self.a + self.b + self.c

    def __str__(self):
        return f"Triangle(a={self.a}, b={self.b}, c={self.c})"


def total_area_v3(shapes):
    return sum(s.area() for s in shapes)


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Classic ABC ===")
    c1 = CircleV1(5)
    r1 = RectangleV1(4, 6)
    t1 = TriangleV1(3, 4, 5)
    for shape in [c1, r1, t1]:
        print(f"{shape} -> Area: {shape.area():.2f}, Perimeter: {shape.perimeter():.2f}")
    print(f"Total area: {total_area_v1([c1, r1, t1]):.2f}")

    try:
        s = ShapeV1()
    except TypeError as e:
        print(f"Cannot create Shape: {e}")

    print("\n=== Approach 2: ABC with Validation + Comparison ===")
    c2 = CircleV2(5)
    r2 = RectangleV2(4, 6)
    t2 = TriangleV2(3, 4, 5)
    for shape in [c2, r2, t2]:
        print(shape.describe())
    shapes_sorted = sorted([c2, r2, t2])
    print(f"Sorted by area: {[str(s) for s in shapes_sorted]}")

    print("\n=== Approach 3: Duck Typing (no ABC) ===")
    c3 = CircleV3(5)
    r3 = RectangleV3(4, 6)
    t3 = TriangleV3(3, 4, 5)
    for shape in [c3, r3, t3]:
        print(f"{shape} -> Area: {shape.area():.2f}, Perimeter: {shape.perimeter():.2f}")

    # Duck typing: ShapeV3() doesn't crash on creation, but crashes on use
    bad = ShapeV3()
    try:
        bad.area()
    except NotImplementedError as e:
        print(f"Caught: {e}")
