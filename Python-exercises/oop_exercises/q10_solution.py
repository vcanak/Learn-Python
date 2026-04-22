"""
SOLUTION 10: The Car Rental Agency
Three different approaches demonstrated.
"""

# ============================================================
# APPROACH 1: Classic factory with if/elif
# ============================================================
class VehicleV1:
    vehicle_type = "Vehicle"

    def __init__(self, brand, model, daily_rate):
        self.brand = brand
        self.model = model
        self.daily_rate = daily_rate
        self.is_rented = False

    def rent(self):
        if self.is_rented:
            print(f"{self} is already rented!")
            return False
        self.is_rented = True
        print(f"{self.brand} {self.model} has been rented.")
        return True

    def return_vehicle(self):
        if not self.is_rented:
            print(f"{self} is not rented!")
            return False
        self.is_rented = False
        print(f"{self.brand} {self.model} has been returned.")
        return True

    def __str__(self):
        status = "Rented" if self.is_rented else "Available"
        return f"{self.brand} {self.model} - {self.daily_rate} TL/day [{status}]"


class EconomyCarV1(VehicleV1):
    vehicle_type = "Economy"


class SUVV1(VehicleV1):
    vehicle_type = "SUV"


class LuxuryCarV1(VehicleV1):
    vehicle_type = "Luxury"


class FleetV1:
    def __init__(self):
        self._vehicles = []

    def add_vehicle(self, vehicle):
        self._vehicles.append(vehicle)

    def __iter__(self):
        return iter(self._vehicles)

    def __len__(self):
        return len(self._vehicles)

    def __getitem__(self, index):
        return self._vehicles[index]

    def available_vehicles(self):
        return [v for v in self._vehicles if not v.is_rented]

    @classmethod
    def from_config(cls, config_list):
        fleet = cls()
        for config in config_list:
            vtype = config["type"].lower()
            if vtype == "economy":
                vehicle = EconomyCarV1(config["brand"], config["model"], config["daily_rate"])
            elif vtype == "suv":
                vehicle = SUVV1(config["brand"], config["model"], config["daily_rate"])
            elif vtype == "luxury":
                vehicle = LuxuryCarV1(config["brand"], config["model"], config["daily_rate"])
            else:
                raise ValueError(f"Unknown vehicle type: {vtype}")
            fleet.add_vehicle(vehicle)
        return fleet

    def summary(self):
        total = len(self._vehicles)
        available = len(self.available_vehicles())
        rented = total - available
        lines = [f"Fleet Summary: {total} vehicles ({available} available, {rented} rented)"]
        for v in self._vehicles:
            lines.append(f"  [{v.vehicle_type}] {v}")
        return "\n".join(lines)


# ============================================================
# APPROACH 2: Factory using a registry dictionary
# ============================================================
class VehicleV2:
    vehicle_type = "Vehicle"
    _registry = {}

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if hasattr(cls, "vehicle_type"):
            VehicleV2._registry[cls.vehicle_type.lower()] = cls

    def __init__(self, brand, model, daily_rate):
        self.brand = brand
        self.model = model
        self.daily_rate = daily_rate
        self.is_rented = False

    @classmethod
    def create(cls, vehicle_type, brand, model, daily_rate):
        klass = cls._registry.get(vehicle_type.lower())
        if klass is None:
            raise ValueError(f"Unknown vehicle type: {vehicle_type}")
        return klass(brand, model, daily_rate)

    def rent(self):
        if self.is_rented:
            print(f"{self} is already rented!")
            return False
        self.is_rented = True
        print(f"{self.brand} {self.model} rented.")
        return True

    def return_vehicle(self):
        if not self.is_rented:
            print(f"{self} is not rented!")
            return False
        self.is_rented = False
        print(f"{self.brand} {self.model} returned.")
        return True

    def __str__(self):
        status = "Rented" if self.is_rented else "Available"
        return f"{self.brand} {self.model} - {self.daily_rate} TL/day [{status}]"


class EconomyCarV2(VehicleV2):
    vehicle_type = "Economy"


class SUVV2(VehicleV2):
    vehicle_type = "SUV"


class LuxuryCarV2(VehicleV2):
    vehicle_type = "Luxury"


class FleetV2:
    def __init__(self, vehicles=None):
        self._vehicles = list(vehicles) if vehicles else []

    def add_vehicle(self, vehicle):
        self._vehicles.append(vehicle)

    def __iter__(self):
        return iter(self._vehicles)

    def __len__(self):
        return len(self._vehicles)

    def __getitem__(self, index):
        return self._vehicles[index]

    def available_vehicles(self):
        return [v for v in self._vehicles if not v.is_rented]

    @classmethod
    def from_config(cls, config_list):
        vehicles = [
            VehicleV2.create(c["type"], c["brand"], c["model"], c["daily_rate"])
            for c in config_list
        ]
        return cls(vehicles)

    def summary(self):
        total = len(self._vehicles)
        available = len(self.available_vehicles())
        rented = total - available
        lines = [f"Fleet Summary: {total} vehicles ({available} available, {rented} rented)"]
        for v in self._vehicles:
            lines.append(f"  [{v.vehicle_type}] {v}")
        return "\n".join(lines)


# ============================================================
# APPROACH 3: Custom iterator class for the fleet
# ============================================================
class VehicleV3:
    vehicle_type = "Vehicle"

    def __init__(self, brand, model, daily_rate):
        self.brand = brand
        self.model = model
        self.daily_rate = daily_rate
        self.is_rented = False

    def rent(self):
        if self.is_rented:
            print(f"Already rented: {self}")
            return False
        self.is_rented = True
        return True

    def return_vehicle(self):
        if not self.is_rented:
            print(f"Not rented: {self}")
            return False
        self.is_rented = False
        return True

    def __str__(self):
        status = "Rented" if self.is_rented else "Available"
        return f"{self.brand} {self.model} - {self.daily_rate} TL/day [{status}]"


class EconomyCarV3(VehicleV3):
    vehicle_type = "Economy"


class SUVV3(VehicleV3):
    vehicle_type = "SUV"


class LuxuryCarV3(VehicleV3):
    vehicle_type = "Luxury"


VEHICLE_MAP = {
    "economy": EconomyCarV3,
    "suv": SUVV3,
    "luxury": LuxuryCarV3,
}


class FleetIterator:
    """Custom iterator that demonstrates __iter__ and __next__."""
    def __init__(self, vehicles):
        self._vehicles = vehicles
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._vehicles):
            raise StopIteration
        vehicle = self._vehicles[self._index]
        self._index += 1
        return vehicle


class FleetV3:
    def __init__(self):
        self._vehicles = []

    def add_vehicle(self, vehicle):
        self._vehicles.append(vehicle)

    def __iter__(self):
        return FleetIterator(self._vehicles)

    def __len__(self):
        return len(self._vehicles)

    def __getitem__(self, index):
        return self._vehicles[index]

    def available_vehicles(self):
        return [v for v in self._vehicles if not v.is_rented]

    @classmethod
    def from_config(cls, config_list):
        fleet = cls()
        for config in config_list:
            vtype = config["type"].lower()
            vehicle_class = VEHICLE_MAP.get(vtype)
            if vehicle_class is None:
                raise ValueError(f"Unknown type: {vtype}")
            fleet.add_vehicle(
                vehicle_class(config["brand"], config["model"], config["daily_rate"])
            )
        return fleet

    def summary(self):
        total = len(self._vehicles)
        available = len(self.available_vehicles())
        rented = total - available
        lines = [f"Fleet: {total} vehicles | Available: {available} | Rented: {rented}"]
        for v in self._vehicles:
            lines.append(f"  [{v.vehicle_type}] {v}")
        return "\n".join(lines)


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    config = [
        {"type": "economy", "brand": "Toyota", "model": "Corolla", "daily_rate": 500},
        {"type": "economy", "brand": "Fiat", "model": "Egea", "daily_rate": 400},
        {"type": "suv", "brand": "Jeep", "model": "Wrangler", "daily_rate": 1200},
        {"type": "luxury", "brand": "BMW", "model": "5 Series", "daily_rate": 2500},
        {"type": "luxury", "brand": "Mercedes", "model": "E-Class", "daily_rate": 2800},
    ]

    print("=== Approach 1: Classic Factory (if/elif) ===")
    fleet1 = FleetV1.from_config(config)
    print(f"Fleet size: {len(fleet1)}")
    for v in fleet1:
        print(f"  {v}")
    fleet1[0].rent()
    fleet1[2].rent()
    print(f"\nAvailable: {len(fleet1.available_vehicles())}")
    fleet1[0].return_vehicle()
    print(fleet1.summary())

    print("\n=== Approach 2: Registry-Based Factory ===")
    fleet2 = FleetV2.from_config(config)
    print(f"Fleet size: {len(fleet2)}")
    fleet2[1].rent()
    fleet2[3].rent()
    print(fleet2.summary())

    print("\n=== Approach 3: Custom Iterator ===")
    fleet3 = FleetV3.from_config(config)
    print(f"Fleet size: {len(fleet3)}")
    print("Iterating with custom FleetIterator:")
    for v in fleet3:
        print(f"  {v}")
    fleet3[4].rent()
    print(fleet3.summary())
