"""
QUESTION 24: The Electronics Warehouse Manifest

Selin manages a small electronics warehouse. Every morning she receives a CSV
file that lists the current devices in stock. The file mixes different device
types such as phones, laptops, and accessories.

She wants an OOP design where:
- each row in the CSV file becomes an object
- different device types are represented by different subclasses
- one Warehouse class can manage them all together

This exercise should combine CSV file operations with inheritance,
polymorphism, and a simple factory-style loading method.

Here is what Selin needs:

- A Device base class with:
    - sku
    - name
    - price
    - stock
    - class attribute device_type = "device"
- The Device class should have:
    - inventory_value() -> price * stock
    - label() -> short readable label
    - to_csv_row() -> returns a dictionary ready for csv.DictWriter
    - __str__ -> readable full description

- Three subclasses:
    - Phone
        - extra attribute: camera_mp
        - class attribute device_type = "phone"
    - Laptop
        - extra attribute: ram_gb
        - class attribute device_type = "laptop"
    - Accessory
        - extra attribute: accessory_kind
        - class attribute device_type = "accessory"
- Each subclass should override label() so it describes its own special detail.

- A Warehouse class with:
    - warehouse_name
    - devices
- devices should store Device objects.
- The Warehouse class should have:
    - add_device(device)
    - __iter__
    - __len__
    - __getitem__
    - total_inventory_value()
    - low_stock(threshold=5) -> returns devices with stock less than or equal
      to threshold
    - summary() -> returns a multi-line string showing:
        - warehouse name
        - total devices
        - total inventory value
        - number of low-stock devices
    - classmethod from_csv(warehouse_name, file_path)
        - reads a CSV file using csv.DictReader
        - expected columns:
            type,sku,name,price,stock,spec
        - type decides which subclass to create
        - spec means:
            - camera_mp for phones
            - ram_gb for laptops
            - accessory_kind for accessories
    - save_inventory(file_path)
        - exports the warehouse data back to CSV using csv.DictWriter

Create the classes and the classmethod.

Use a CSV file like this for testing:
    type,sku,name,price,stock,spec
    phone,P-100,Galaxy Mini,18000,4,108
    laptop,L-200,CodeBook 14,32000,2,16
    accessory,A-300,Wireless Mouse,900,15,Mouse
    accessory,A-301,USB-C Cable,250,5,Cable

Test with:
    warehouse = Warehouse.from_csv("North Depot", "q24_sample_devices.csv")

    print(warehouse.summary())
    print(f"Total device objects: {len(warehouse)}")
    print(warehouse[0])

    print("Low-stock devices:")
    for device in warehouse.low_stock():
        print(device.label())

    warehouse.save_inventory("q24_inventory_export.csv")

    print("All devices:")
    for device in warehouse:
        print(device)

OOP Concepts: inheritance, polymorphism, factory-style classmethod, __iter__, __len__, __getitem__, csv.DictReader, csv.DictWriter
"""
