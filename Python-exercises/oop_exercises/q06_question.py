"""
QUESTION 6: The Custom PC Shop

Emre runs a small computer shop where he builds custom PCs for gamers.
Each computer is made up of separate components — a CPU, a GPU, and RAM.
He realized that a Computer is not a type of CPU; rather, a Computer
HAS a CPU, HAS a GPU, and HAS RAM. This is composition, not inheritance.

Here's what Emre needs:

- A CPU class with: brand, model, cores, speed_ghz
  It should have a benchmark() method returning cores * speed_ghz.
- A GPU class with: brand, model, vram_gb
  It should have a benchmark() method returning vram_gb * 1000.
- A RAM class with: brand, capacity_gb, speed_mhz
  It should have a benchmark() method returning capacity_gb * speed_mhz.
- A Computer class that takes a name, cpu, gpu, and ram as components.
  It should have:
    - total_benchmark() that sums all component benchmarks.
    - upgrade_ram(new_ram) that replaces the current RAM with a new one.
    - __str__ that shows the build nicely, e.g.:
        "Gaming PC: CPU(Intel i7, 8 cores @ 4.5GHz) | GPU(NVIDIA RTX 4070, 12GB) | RAM(Corsair 32GB @ 3200MHz)"

Create all four classes and test the composition relationship.

Test with:
    cpu = CPU("Intel", "i7-13700K", 16, 5.4)
    gpu = GPU("NVIDIA", "RTX 4070", 12)
    ram = RAM("Corsair", 16, 3200)
    pc = Computer("Gaming Beast", cpu, gpu, ram)

    print(pc)
    print(f"Total benchmark: {pc.total_benchmark()}")

    new_ram = RAM("G.Skill", 32, 3600)
    pc.upgrade_ram(new_ram)
    print(pc)
    print(f"New benchmark: {pc.total_benchmark()}")

OOP Concepts: Composition (HAS-A), object collaboration, loose coupling
"""
