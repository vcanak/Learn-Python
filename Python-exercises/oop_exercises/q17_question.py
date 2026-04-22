"""
QUESTION 17: The Neighborhood Food Couriers

Mina runs a local food delivery app. She works with bike couriers, scooter
couriers, and car couriers. All of them can deliver an order, estimate how
long it will take, and calculate a delivery fee, but each vehicle type does
those things differently.

She wants one shared system so the app can put different courier objects in
the same list and still call the same methods on all of them.

Here's what Mina needs:

- A base Courier class with:
    - courier_name
    - zone
- All couriers should have:
    - deliver(distance_km) -> returns a string describing the delivery
    - eta_minutes(distance_km) -> returns the estimated delivery time
    - delivery_fee(distance_km) -> returns the delivery fee
- The base Courier should have:
    - route_summary(distance_km) -> returns:
      "[BikeCourier] Arda - Kadikoy | Fee: 36.00 TL | ETA: 30 min"
- A BikeCourier subclass with an extra bag_capacity attribute.
  Its fee should be distance_km * 6
  Its ETA should be distance_km * 5
- A ScooterCourier subclass with an extra battery_percent attribute.
  Its fee should be distance_km * 8
  Its ETA should be distance_km * 3
- A CarCourier subclass with an extra trunk_space_liters attribute.
  Its fee should be distance_km * 10 + 15
  Its ETA should be distance_km * 4
- Write a function dispatch_report(couriers, distance_km) that takes a mixed
  list of couriers and prints each route summary and delivery message.

Create the base class and the three subclasses.
Do NOT use abstract classes. Use regular inheritance and method overriding.

Test with:
    c1 = BikeCourier("Arda", "Kadikoy", 18)
    c2 = ScooterCourier("Melis", "Besiktas", 82)
    c3 = CarCourier("Okan", "Sisli", 420)

    dispatch_report([c1, c2, c3], 6)
    print(c2.delivery_fee(6))
    print(c3.route_summary(6))

OOP Concepts: Inheritance, method overriding, polymorphism, shared interface without ABC
"""
