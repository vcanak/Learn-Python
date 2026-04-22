"""
SOLUTION 6: The Custom PC Shop
Three different approaches demonstrated.
"""

# ============================================================
# APPROACH 1: Simple composition with direct attributes
# ============================================================
class CPUV1:
    def __init__(self, brand, model, cores, speed_ghz):
        self.brand = brand
        self.model = model
        self.cores = cores
        self.speed_ghz = speed_ghz

    def benchmark(self):
        return self.cores * self.speed_ghz

    def __str__(self):
        return f"CPU({self.brand} {self.model}, {self.cores} cores @ {self.speed_ghz}GHz)"


class GPUV1:
    def __init__(self, brand, model, vram_gb):
        self.brand = brand
        self.model = model
        self.vram_gb = vram_gb

    def benchmark(self):
        return self.vram_gb * 1000

    def __str__(self):
        return f"GPU({self.brand} {self.model}, {self.vram_gb}GB)"


class RAMV1:
    def __init__(self, brand, capacity_gb, speed_mhz):
        self.brand = brand
        self.capacity_gb = capacity_gb
        self.speed_mhz = speed_mhz

    def benchmark(self):
        return self.capacity_gb * self.speed_mhz

    def __str__(self):
        return f"RAM({self.brand} {self.capacity_gb}GB @ {self.speed_mhz}MHz)"


class ComputerV1:
    def __init__(self, name, cpu, gpu, ram):
        self.name = name
        self.cpu = cpu
        self.gpu = gpu
        self.ram = ram

    def total_benchmark(self):
        return self.cpu.benchmark() + self.gpu.benchmark() + self.ram.benchmark()

    def upgrade_ram(self, new_ram):
        old = self.ram
        self.ram = new_ram
        print(f"RAM upgraded from {old} to {new_ram}")

    def __str__(self):
        return f"{self.name}: {self.cpu} | {self.gpu} | {self.ram}"


# ============================================================
# APPROACH 2: Using a Component base class (uniform interface)
# ============================================================
class Component:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def benchmark(self):
        raise NotImplementedError


class CPUV2(Component):
    def __init__(self, brand, model, cores, speed_ghz):
        super().__init__(brand, model)
        self.cores = cores
        self.speed_ghz = speed_ghz

    def benchmark(self):
        return self.cores * self.speed_ghz

    def __str__(self):
        return f"CPU({self.brand} {self.model}, {self.cores}C @ {self.speed_ghz}GHz)"


class GPUV2(Component):
    def __init__(self, brand, model, vram_gb):
        super().__init__(brand, model)
        self.vram_gb = vram_gb

    def benchmark(self):
        return self.vram_gb * 1000

    def __str__(self):
        return f"GPU({self.brand} {self.model}, {self.vram_gb}GB)"


class RAMV2(Component):
    def __init__(self, brand, model, capacity_gb, speed_mhz):
        super().__init__(brand, model)
        self.capacity_gb = capacity_gb
        self.speed_mhz = speed_mhz

    def benchmark(self):
        return self.capacity_gb * self.speed_mhz

    def __str__(self):
        return f"RAM({self.brand} {self.model}, {self.capacity_gb}GB @ {self.speed_mhz}MHz)"


class ComputerV2:
    def __init__(self, name, **components):
        self.name = name
        self.components = components

    def total_benchmark(self):
        return sum(c.benchmark() for c in self.components.values())

    def upgrade(self, slot, new_component):
        if slot not in self.components:
            print(f"No slot named '{slot}'!")
            return
        old = self.components[slot]
        self.components[slot] = new_component
        print(f"Upgraded {slot}: {old} -> {new_component}")

    def __str__(self):
        parts = " | ".join(str(c) for c in self.components.values())
        return f"{self.name}: {parts}"


# ============================================================
# APPROACH 3: Using a list of components (flexible builds)
# ============================================================
class CPUV3:
    component_type = "CPU"

    def __init__(self, brand, model, cores, speed_ghz):
        self.brand = brand
        self.model = model
        self.cores = cores
        self.speed_ghz = speed_ghz

    def benchmark(self):
        return self.cores * self.speed_ghz

    def __str__(self):
        return f"CPU({self.brand} {self.model}, {self.cores}C @ {self.speed_ghz}GHz)"


class GPUV3:
    component_type = "GPU"

    def __init__(self, brand, model, vram_gb):
        self.brand = brand
        self.model = model
        self.vram_gb = vram_gb

    def benchmark(self):
        return self.vram_gb * 1000

    def __str__(self):
        return f"GPU({self.brand} {self.model}, {self.vram_gb}GB)"


class RAMV3:
    component_type = "RAM"

    def __init__(self, brand, capacity_gb, speed_mhz):
        self.brand = brand
        self.capacity_gb = capacity_gb
        self.speed_mhz = speed_mhz

    def benchmark(self):
        return self.capacity_gb * self.speed_mhz

    def __str__(self):
        return f"RAM({self.brand} {self.capacity_gb}GB @ {self.speed_mhz}MHz)"


class ComputerV3:
    def __init__(self, name, components):
        self.name = name
        self._components = {c.component_type: c for c in components}

    def total_benchmark(self):
        return sum(c.benchmark() for c in self._components.values())

    def upgrade_ram(self, new_ram):
        self._components["RAM"] = new_ram

    def get_component(self, component_type):
        return self._components.get(component_type)

    def __str__(self):
        parts = " | ".join(str(c) for c in self._components.values())
        return f"{self.name}: {parts}"


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Simple Composition ===")
    cpu = CPUV1("Intel", "i7-13700K", 16, 5.4)
    gpu = GPUV1("NVIDIA", "RTX 4070", 12)
    ram = RAMV1("Corsair", 16, 3200)
    pc = ComputerV1("Gaming Beast", cpu, gpu, ram)
    print(pc)
    print(f"Total benchmark: {pc.total_benchmark()}")
    pc.upgrade_ram(RAMV1("G.Skill", 32, 3600))
    print(pc)
    print(f"New benchmark: {pc.total_benchmark()}")

    print("\n=== Approach 2: Component Base + Dict ===")
    pc2 = ComputerV2(
        "Workstation",
        cpu=CPUV2("AMD", "Ryzen 9", 16, 5.7),
        gpu=GPUV2("NVIDIA", "RTX 4090", 24),
        ram=RAMV2("Kingston", "Fury", 64, 4800),
    )
    print(pc2)
    print(f"Benchmark: {pc2.total_benchmark()}")
    pc2.upgrade("ram", RAMV2("Corsair", "Dominator", 128, 5600))
    print(pc2)

    print("\n=== Approach 3: Component Type Registry ===")
    parts = [
        CPUV3("Intel", "i5-13600K", 14, 5.1),
        GPUV3("AMD", "RX 7800 XT", 16),
        RAMV3("G.Skill", 32, 3600),
    ]
    pc3 = ComputerV3("Budget Gamer", parts)
    print(pc3)
    print(f"Benchmark: {pc3.total_benchmark()}")
