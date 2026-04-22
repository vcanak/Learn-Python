"""
QUESTION 5: The Architecture Firm

Elif is an architect who uses a custom design tool. The tool needs to
calculate the area and perimeter of different shapes for floor plans.
Her boss insists that every shape in the system MUST have area() and
perimeter() methods — no exceptions. If a developer forgets to implement
one, the program should crash immediately with a clear error, not
silently produce wrong results.

Here's what the firm needs:

- An abstract base class called Shape that enforces area() and perimeter()
  methods. No one should be able to create a Shape directly.
- A Circle class (requires radius).
- A Rectangle class (requires width and height).
- A Triangle class (requires three sides: a, b, c).
  The triangle's area should be calculated using Heron's formula:
    s = (a + b + c) / 2
    area = sqrt(s * (s-a) * (s-b) * (s-c))
- Each shape should have a __str__ that describes it, e.g.:
    "Circle(radius=5)"
    "Rectangle(width=4, height=6)"
    "Triangle(a=3, b=4, c=5)"
- Write a function total_area(shapes) that takes a list of shapes and
  returns the sum of all their areas.

Create the abstract base class and three concrete shape classes.

Test with:
    from math import pi

    c = Circle(5)
    r = Rectangle(4, 6)
    t = Triangle(3, 4, 5)

    print(c, "->", f"Area: {c.area():.2f}, Perimeter: {c.perimeter():.2f}")
    print(r, "->", f"Area: {r.area():.2f}, Perimeter: {r.perimeter():.2f}")
    print(t, "->", f"Area: {t.area():.2f}, Perimeter: {t.perimeter():.2f}")

    shapes = [c, r, t]
    print(f"Total area: {total_area(shapes):.2f}")

    # This should raise TypeError:
    # s = Shape()

OOP Concepts: Abstract Base Classes (ABC), @abstractmethod, enforcing interfaces
"""
