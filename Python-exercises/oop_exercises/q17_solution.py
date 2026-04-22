"""
SOLUTION 17: The Neighborhood Food Couriers

Why we need polymorphism here:
- The app wants to work with many courier types in one list.
- Each courier should respond to the same method calls, but with behavior
  that matches its own vehicle type.

Purpose of this exercise:
- Show how regular inheritance and method overriding can create a shared
  interface without using abstract classes.

Simple analogy:
- A dispatcher gives the same delivery request to a bike, scooter, or car
  courier, but each one reaches the address in its own way.

Three different approaches demonstrated.
"""

# ============================================================
# APPROACH 1: Regular inheritance with direct overrides
# ============================================================
# Why this approach:
# This is the simplest way to learn polymorphism without ABCs. The parent
# class gives the shared structure, and child classes override the parts
# that are different.
# Analogy: the dispatch app shows the same buttons for all couriers, while
# the travel logic behind those buttons changes by vehicle.
class CourierV1:
    def __init__(self, courier_name, zone):
        self.courier_name = courier_name
        self.zone = zone

    def deliver(self, distance_km):
        return f"{self.courier_name} completed a delivery in {self.zone}."

    def eta_minutes(self, distance_km):
        return int(distance_km * 6)

    def delivery_fee(self, distance_km):
        return distance_km * 5

    def route_summary(self, distance_km):
        return (
            f"[{type(self).__name__}] {self.courier_name} - {self.zone} | "
            f"Fee: {self.delivery_fee(distance_km):.2f} TL | "
            f"ETA: {self.eta_minutes(distance_km)} min"
        )


class BikeCourierV1(CourierV1):
    def __init__(self, courier_name, zone, bag_capacity):
        super().__init__(courier_name, zone)
        self.bag_capacity = bag_capacity

    def deliver(self, distance_km):
        return f"{self.courier_name} is delivering by bike with a {self.bag_capacity}L bag."

    def eta_minutes(self, distance_km):
        return int(distance_km * 5)

    def delivery_fee(self, distance_km):
        return distance_km * 6


class ScooterCourierV1(CourierV1):
    def __init__(self, courier_name, zone, battery_percent):
        super().__init__(courier_name, zone)
        self.battery_percent = battery_percent

    def deliver(self, distance_km):
        return (
            f"{self.courier_name} is delivering by scooter. "
            f"Battery: {self.battery_percent}%."
        )

    def eta_minutes(self, distance_km):
        return int(distance_km * 3)

    def delivery_fee(self, distance_km):
        return distance_km * 8


class CarCourierV1(CourierV1):
    def __init__(self, courier_name, zone, trunk_space_liters):
        super().__init__(courier_name, zone)
        self.trunk_space_liters = trunk_space_liters

    def deliver(self, distance_km):
        return (
            f"{self.courier_name} is delivering by car with "
            f"{self.trunk_space_liters}L trunk space."
        )

    def eta_minutes(self, distance_km):
        return int(distance_km * 4)

    def delivery_fee(self, distance_km):
        return distance_km * 10 + 15


def dispatch_report_v1(couriers, distance_km):
    print("=" * 55)
    print("DISPATCH REPORT")
    print("=" * 55)
    for courier in couriers:
        print(courier.route_summary(distance_km))
        print(f"  Delivery: {courier.deliver(distance_km)}")
        print()


# ============================================================
# APPROACH 2: Using class labels and helper methods
# ============================================================
# Why this approach:
# After the direct version, we can make the parent class a bit more
# readable by letting subclasses define a few focused pieces of behavior.
# Analogy: the dispatch board uses one template, and each courier type just
# fills in its own badge label and travel math.
class CourierV2:
    courier_label = "Courier"

    def __init__(self, courier_name, zone):
        self.courier_name = courier_name
        self.zone = zone

    def deliver(self, distance_km):
        return f"{self.courier_name} is on the way."

    def eta_minutes(self, distance_km):
        return int(distance_km * 6)

    def delivery_fee(self, distance_km):
        return distance_km * 5

    def _extra_details(self):
        return ""

    def route_summary(self, distance_km):
        base = (
            f"[{self.courier_label}] {self.courier_name} - {self.zone} | "
            f"Fee: {self.delivery_fee(distance_km):.2f} TL | "
            f"ETA: {self.eta_minutes(distance_km)} min"
        )
        extra = self._extra_details()
        return f"{base} | {extra}" if extra else base


class BikeCourierV2(CourierV2):
    courier_label = "BikeCourier"

    def __init__(self, courier_name, zone, bag_capacity):
        super().__init__(courier_name, zone)
        self.bag_capacity = bag_capacity

    def deliver(self, distance_km):
        return f"Bike courier {self.courier_name} is cycling through {self.zone}."

    def eta_minutes(self, distance_km):
        return int(distance_km * 5)

    def delivery_fee(self, distance_km):
        return distance_km * 6

    def _extra_details(self):
        return f"Bag: {self.bag_capacity}L"


class ScooterCourierV2(CourierV2):
    courier_label = "ScooterCourier"

    def __init__(self, courier_name, zone, battery_percent):
        super().__init__(courier_name, zone)
        self.battery_percent = battery_percent

    def deliver(self, distance_km):
        return f"Scooter courier {self.courier_name} is taking the fastest route."

    def eta_minutes(self, distance_km):
        return int(distance_km * 3)

    def delivery_fee(self, distance_km):
        return distance_km * 8

    def _extra_details(self):
        return f"Battery: {self.battery_percent}%"


class CarCourierV2(CourierV2):
    courier_label = "CarCourier"

    def __init__(self, courier_name, zone, trunk_space_liters):
        super().__init__(courier_name, zone)
        self.trunk_space_liters = trunk_space_liters

    def deliver(self, distance_km):
        return f"Car courier {self.courier_name} is carrying larger orders."

    def eta_minutes(self, distance_km):
        return int(distance_km * 4)

    def delivery_fee(self, distance_km):
        return distance_km * 10 + 15

    def _extra_details(self):
        return f"Trunk: {self.trunk_space_liters}L"


def dispatch_report_v2(couriers, distance_km):
    print("=" * 55)
    print("DISPATCH REPORT")
    print("=" * 55)
    for courier in couriers:
        print(courier.route_summary(distance_km))
        print(f"  Delivery: {courier.deliver(distance_km)}")
        print()


# ============================================================
# APPROACH 3: Duck typing without a shared parent
# ============================================================
# Why this approach:
# Polymorphism does not require inheritance. Different classes can still be
# used together if they provide the same method names.
# Analogy: the dispatcher does not care which company a courier comes from,
# only that the courier can answer the same delivery questions.
class BikeCourierV3:
    def __init__(self, courier_name, zone, bag_capacity):
        self.courier_name = courier_name
        self.zone = zone
        self.bag_capacity = bag_capacity

    def deliver(self, distance_km):
        return f"{self.courier_name} rides a bike delivery route with {self.bag_capacity}L bag space."

    def eta_minutes(self, distance_km):
        return int(distance_km * 5)

    def delivery_fee(self, distance_km):
        return distance_km * 6

    def route_summary(self, distance_km):
        return (
            f"[BikeCourier] {self.courier_name} - {self.zone} | "
            f"Fee: {self.delivery_fee(distance_km):.2f} TL | "
            f"ETA: {self.eta_minutes(distance_km)} min"
        )


class ScooterCourierV3:
    def __init__(self, courier_name, zone, battery_percent):
        self.courier_name = courier_name
        self.zone = zone
        self.battery_percent = battery_percent

    def deliver(self, distance_km):
        return f"{self.courier_name} rides a scooter route with {self.battery_percent}% battery."

    def eta_minutes(self, distance_km):
        return int(distance_km * 3)

    def delivery_fee(self, distance_km):
        return distance_km * 8

    def route_summary(self, distance_km):
        return (
            f"[ScooterCourier] {self.courier_name} - {self.zone} | "
            f"Fee: {self.delivery_fee(distance_km):.2f} TL | "
            f"ETA: {self.eta_minutes(distance_km)} min"
        )


class CarCourierV3:
    def __init__(self, courier_name, zone, trunk_space_liters):
        self.courier_name = courier_name
        self.zone = zone
        self.trunk_space_liters = trunk_space_liters

    def deliver(self, distance_km):
        return f"{self.courier_name} drives a car route with {self.trunk_space_liters}L trunk capacity."

    def eta_minutes(self, distance_km):
        return int(distance_km * 4)

    def delivery_fee(self, distance_km):
        return distance_km * 10 + 15

    def route_summary(self, distance_km):
        return (
            f"[CarCourier] {self.courier_name} - {self.zone} | "
            f"Fee: {self.delivery_fee(distance_km):.2f} TL | "
            f"ETA: {self.eta_minutes(distance_km)} min"
        )


def dispatch_report_v3(couriers, distance_km):
    print("=" * 55)
    print("DISPATCH REPORT")
    print("=" * 55)
    for courier in couriers:
        print(courier.route_summary(distance_km))
        print(f"  Delivery: {courier.deliver(distance_km)}")
        print()


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Regular Inheritance ===")
    c1 = BikeCourierV1("Arda", "Kadikoy", 18)
    c2 = ScooterCourierV1("Melis", "Besiktas", 82)
    c3 = CarCourierV1("Okan", "Sisli", 420)
    dispatch_report_v1([c1, c2, c3], 6)
    print(c2.delivery_fee(6))
    print(c3.route_summary(6))

    print("\n=== Approach 2: Labels + Helpers ===")
    c4 = BikeCourierV2("Deniz", "Uskudar", 15)
    c5 = ScooterCourierV2("Sena", "Beyoglu", 67)
    c6 = CarCourierV2("Tolga", "Bakirkoy", 500)
    dispatch_report_v2([c4, c5, c6], 8)

    print("\n=== Approach 3: Duck Typing ===")
    c7 = BikeCourierV3("Mert", "Maltepe", 20)
    c8 = ScooterCourierV3("Asli", "Levent", 91)
    c9 = CarCourierV3("Bora", "Atasehir", 380)
    dispatch_report_v3([c7, c8, c9], 5)
