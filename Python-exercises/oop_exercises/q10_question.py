"""
QUESTION 10: The Car Rental Agency

Osman runs a car rental agency near the airport. He has different types
of vehicles — economy cars, SUVs, and luxury cars. He wants a system
where he can:
  1) Create vehicles from a config dictionary (factory pattern)
  2) Iterate through his fleet easily
  3) Track which vehicles are rented and which are available

Here's what Osman needs:

- A Vehicle base class with: brand, model, daily_rate, is_rented (default False).
  It should have:
    - rent() and return_vehicle() methods (with appropriate checks).
    - __str__: "Toyota Corolla - 500 TL/day [Available]"
- Three subclasses: EconomyCar, SUV, LuxuryCar.
  Each has a class attribute vehicle_type ("Economy", "SUV", "Luxury").
- A Fleet class that manages a collection of vehicles. It should:
    - Have an add_vehicle(vehicle) method.
    - Be iterable: for vehicle in fleet: ...
    - Have available_vehicles() returning only non-rented vehicles.
    - Have a class method from_config(config_list) that creates a fleet
      from a list of dictionaries like:
        [
            {"type": "economy", "brand": "Toyota", "model": "Corolla", "daily_rate": 500},
            {"type": "suv", "brand": "Jeep", "model": "Wrangler", "daily_rate": 1200},
        ]
    - Have __len__ returning total number of vehicles.
    - Have a summary() showing fleet status.

Test with:
    config = [
        {"type": "economy", "brand": "Toyota", "model": "Corolla", "daily_rate": 500},
        {"type": "economy", "brand": "Fiat", "model": "Egea", "daily_rate": 400},
        {"type": "suv", "brand": "Jeep", "model": "Wrangler", "daily_rate": 1200},
        {"type": "luxury", "brand": "BMW", "model": "5 Series", "daily_rate": 2500},
        {"type": "luxury", "brand": "Mercedes", "model": "E-Class", "daily_rate": 2800},
    ]

    fleet = Fleet.from_config(config)
    print(f"Fleet size: {len(fleet)}")

    # Iterate
    for vehicle in fleet:
        print(vehicle)

    # Rent some
    fleet[0].rent()
    fleet[2].rent()

    print(f"\nAvailable vehicles ({len(fleet.available_vehicles())}):")
    for v in fleet.available_vehicles():
        print(f"  {v}")

    fleet[0].return_vehicle()
    print(fleet.summary())

OOP Concepts: Factory pattern, __iter__, __next__, __len__, __getitem__, classmethod
"""
