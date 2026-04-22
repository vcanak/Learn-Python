"""
SOLUTION 24: The Electronics Warehouse Manifest

Why CSV handling and inheritance fit well together here:
- A CSV file gives us raw rows, but inheritance lets us convert those rows
  into richer objects with type-specific behavior.
- This means the program can treat all devices as "Device" objects while still
  letting phones, laptops, and accessories describe themselves differently.
- A warehouse manager class can then work with one mixed collection instead of
  separate lists for every device type.

Purpose of this exercise:
- Show how csv.DictReader can feed a simple factory method.
- Show how inheritance and polymorphism help one manager class handle many
  related object types.
- Show how csv.DictWriter can export object data back into a CSV file.

Simple analogy:
- Imagine a receiving desk in a warehouse. Every box arrives with a paper
  label, but the staff sorts each box into the right shelf type. The CSV file
  is the incoming paper list, and the objects are the correctly sorted items.

One clear approach is demonstrated below.
"""

import csv
import os


class Device:
    """
    Base class for all device objects.

    The base class keeps the shared data and behavior that every device should
    have, no matter which concrete subclass it belongs to.
    """

    device_type = "device"

    def __init__(self, sku, name, price, stock):
        # Shared fields are stored here so all subclasses inherit them.
        self.sku = sku
        self.name = name
        self.price = price
        self.stock = stock

    def inventory_value(self):
        """
        Return the total value of this device line in stock.
        """
        return self.price * self.stock

    def label(self):
        """
        Return a short human-readable label.

        Subclasses override this method so the label includes type-specific
        details.
        """
        return f"[{self.device_type}] {self.sku} - {self.name}"

    def spec_for_csv(self):
        """
        Return the extra "spec" value that should be saved to the CSV file.

        The base class returns an empty string. Real subclasses replace this
        with their own value.
        """
        return ""

    def to_csv_row(self):
        """
        Convert this object into a dictionary for csv.DictWriter.
        """
        return {
            "type": self.device_type,
            "sku": self.sku,
            "name": self.name,
            "price": f"{self.price:.2f}",
            "stock": self.stock,
            "spec": self.spec_for_csv(),
        }

    def __str__(self):
        """
        Return a full printable description of the device.
        """
        return (
            f"{self.label()} | "
            f"Unit price: {self.price:.2f} TL | "
            f"Stock: {self.stock} | "
            f"Inventory value: {self.inventory_value():.2f} TL"
        )


class Phone(Device):
    """
    Represent a phone device.
    """

    device_type = "phone"

    def __init__(self, sku, name, price, stock, camera_mp):
        # First initialize the shared fields through the base class.
        super().__init__(sku, name, price, stock)

        # Then save the subclass-specific detail.
        self.camera_mp = camera_mp

    def label(self):
        """
        Return a short label that includes camera information.
        """
        return f"[Phone] {self.sku} - {self.name} | Camera: {self.camera_mp} MP"

    def spec_for_csv(self):
        """
        Return the phone's extra CSV value.
        """
        return self.camera_mp


class Laptop(Device):
    """
    Represent a laptop device.
    """

    device_type = "laptop"

    def __init__(self, sku, name, price, stock, ram_gb):
        super().__init__(sku, name, price, stock)
        self.ram_gb = ram_gb

    def label(self):
        """
        Return a short label that includes RAM information.
        """
        return f"[Laptop] {self.sku} - {self.name} | RAM: {self.ram_gb} GB"

    def spec_for_csv(self):
        """
        Return the laptop's extra CSV value.
        """
        return self.ram_gb


class Accessory(Device):
    """
    Represent an accessory device.
    """

    device_type = "accessory"

    def __init__(self, sku, name, price, stock, accessory_kind):
        super().__init__(sku, name, price, stock)
        self.accessory_kind = accessory_kind

    def label(self):
        """
        Return a short label that includes the accessory kind.
        """
        return (
            f"[Accessory] {self.sku} - {self.name} | "
            f"Kind: {self.accessory_kind}"
        )

    def spec_for_csv(self):
        """
        Return the accessory's extra CSV value.
        """
        return self.accessory_kind


class Warehouse:
    """
    Manage a mixed collection of device objects.

    This class owns the file-loading and file-saving workflow and keeps the
    collection organized in one place.
    """

    def __init__(self, warehouse_name):
        self.warehouse_name = warehouse_name
        self.devices = []

    def add_device(self, device):
        """
        Add one already-created device object to the warehouse.
        """
        self.devices.append(device)

    def __iter__(self):
        """
        Allow: for device in warehouse
        """
        return iter(self.devices)

    def __len__(self):
        """
        Allow: len(warehouse)
        """
        return len(self.devices)

    def __getitem__(self, index):
        """
        Allow index access such as warehouse[0].
        """
        return self.devices[index]

    @staticmethod
    def create_device_from_row(row):
        """
        Turn one CSV row into the correct device subclass.

        This method acts like a simple factory. It reads the "type" column and
        decides which object should be created.
        """
        device_type = row["type"].strip().lower()
        sku = row["sku"].strip()
        name = row["name"].strip()
        price = float(row["price"])
        stock = int(row["stock"])
        spec = row["spec"].strip()

        if device_type == "phone":
            return Phone(sku, name, price, stock, int(spec))

        if device_type == "laptop":
            return Laptop(sku, name, price, stock, int(spec))

        if device_type == "accessory":
            return Accessory(sku, name, price, stock, spec)

        raise ValueError(f"Unknown device type: {device_type}")

    @classmethod
    def from_csv(cls, warehouse_name, file_path):
        """
        Build a brand-new Warehouse object from a CSV file.

        Because this is a classmethod, it can create and return cls(...)
        instead of requiring an already-existing warehouse object.
        """
        warehouse = cls(warehouse_name)

        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if not any(row.values()):
                    continue

                device = cls.create_device_from_row(row)
                warehouse.add_device(device)

        return warehouse

    def total_inventory_value(self):
        """
        Add up the inventory value of every stored device object.
        """
        total = 0.0
        for device in self.devices:
            total += device.inventory_value()
        return total

    def low_stock(self, threshold=5):
        """
        Return the devices whose stock is at or below the chosen threshold.
        """
        return [device for device in self.devices if device.stock <= threshold]

    def save_inventory(self, file_path):
        """
        Export the current warehouse state to a CSV file.
        """
        fieldnames = ["type", "sku", "name", "price", "stock", "spec"]

        with open(file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for device in self.devices:
                writer.writerow(device.to_csv_row())

        return f"Saved warehouse export to {file_path!r}."

    def summary(self):
        """
        Return a multi-line warehouse summary.
        """
        low_stock_devices = self.low_stock()

        lines = [
            "=" * 60,
            f"WAREHOUSE SUMMARY: {self.warehouse_name}",
            "=" * 60,
            f"Total device objects: {len(self)}",
            f"Total inventory value: {self.total_inventory_value():.2f} TL",
            f"Low-stock devices: {len(low_stock_devices)}",
        ]

        if low_stock_devices:
            labels = ", ".join(device.sku for device in low_stock_devices)
            lines.append(f"Low-stock SKUs: {labels}")
        else:
            lines.append("Low-stock SKUs: None")

        return "\n".join(lines)


if __name__ == "__main__":
    input_path = "q24_sample_devices.csv"
    output_path = "q24_inventory_export.csv"

    try:
        # Create a sample CSV file so the demonstration can run immediately.
        with open(input_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["type", "sku", "name", "price", "stock", "spec"])
            writer.writerow(["phone", "P-100", "Galaxy Mini", 18000, 4, 108])
            writer.writerow(["laptop", "L-200", "CodeBook 14", 32000, 2, 16])
            writer.writerow(["accessory", "A-300", "Wireless Mouse", 900, 15, "Mouse"])
            writer.writerow(["accessory", "A-301", "USB-C Cable", 250, 5, "Cable"])

        warehouse = Warehouse.from_csv("North Depot", input_path)

        print(warehouse.summary())
        print()
        print(f"Total device objects: {len(warehouse)}")
        print(warehouse[0])
        print()

        print("Low-stock devices:")
        for device in warehouse.low_stock():
            print(device.label())

        print()
        print("All devices:")
        for device in warehouse:
            print(device)

        print()
        print(warehouse.save_inventory(output_path))
        print()
        print("Exported CSV content:")
        with open(output_path, "r", encoding="utf-8") as file:
            print(file.read().strip())
    finally:
        for path in (input_path, output_path):
            if os.path.exists(path):
                os.remove(path)
