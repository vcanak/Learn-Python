# Exercise-2
# Goals analysis: mode and variance
# Two approaches: manual calculation vs statistics library

import math
import statistics

# ============================================================
# COMMON: Collect input
# ============================================================

n = int(input("How many players participated? "))

goals = []
for i in range(n):
    g = int(input(f"Enter goals for player {i + 1}: "))
    goals.append(g)


# ============================================================
# APPROACH 1 — Manual (no library imports)
# ============================================================
# This approach builds everything from scratch so you understand
# exactly what mode and variance mean mathematically.

# --- Mode (manual) ---
# Mode = the value that appears MOST FREQUENTLY.
# Step 1: Count how many times each value appears using a dict.
# Step 2: Find the highest count.
# Step 3: Pick the smallest value among those with the highest count.

frequency = {}
for g in goals:
    # .get(g, 0) returns the current count, or 0 if not seen yet
    frequency[g] = frequency.get(g, 0) + 1

max_freq = max(frequency.values())
# There may be ties (e.g., two values both appear 3 times).
# We collect all of them, then pick the smallest.
mode_candidates = [k for k, v in frequency.items() if v == max_freq]
manual_mode = min(mode_candidates)

# --- Variance (manual) ---
# Variance measures how SPREAD OUT the data is.
# Formula (population variance):
#   1. Calculate the mean (average).
#   2. For each value, compute (value - mean)^2.
#   3. Average those squared differences.

manual_mean = sum(goals) / len(goals)
manual_variance = sum((g - manual_mean) ** 2 for g in goals) / len(goals)

print("\n--- Approach 1: Manual ---")
print(f"Mode: {manual_mode}")
print(f"Mean: {manual_mean}")
print(f"Variance: {manual_variance}")
print(f"Output: {manual_mode} {manual_variance}")


# ============================================================
# APPROACH 2 — Using the statistics library
# ============================================================
# Python's built-in `statistics` module provides ready-made
# functions for common statistical calculations.
#
# statistics.mode()      -> most common value
# statistics.mean()      -> average
# statistics.pvariance() -> population variance (divides by N)
# statistics.variance()  -> sample variance (divides by N-1)
#
# NOTE on variance types:
#   pvariance (population) -> divides by N      (use for full data)
#   variance  (sample)     -> divides by N-1    (use for a sample)
#   The exercise asks for population variance (divide by N),
#   so we use pvariance().

lib_mode = statistics.mode(goals)
lib_mean = statistics.mean(goals)
lib_pvariance = statistics.pvariance(goals)    # population (N)
lib_svariance = statistics.variance(goals)     # sample (N-1)

print("\n--- Approach 2: statistics library ---")
print(f"Mode: {lib_mode}")
print(f"Mean: {lib_mean}")
print(f"Population variance (pvariance): {lib_pvariance}")
print(f"Sample variance     (variance):  {lib_svariance}")
print(f"Output: {lib_mode} {lib_pvariance}")


# ============================================================
# BONUS — Using math library for individual steps
# ============================================================
# The math module doesn't have mode/variance directly, but it
# has useful helpers: math.fsum() for precise float sums, and
# math.sqrt() if you also need standard deviation.

# math.fsum() is more accurate than sum() for floating-point
# numbers — it reduces rounding errors in long lists.
math_mean = math.fsum(goals) / len(goals)
math_variance = math.fsum((g - math_mean) ** 2 for g in goals) / len(goals)
math_std_dev = math.sqrt(math_variance)

print("\n--- Bonus: math library helpers ---")
print(f"Mean (math.fsum):     {math_mean}")
print(f"Variance (math.fsum): {math_variance}")
print(f"Std deviation:        {math_std_dev}")


# ============================================================
# COMPARISON: Why use which?
# ============================================================
# +-------------------+----------------------------------+
# | Approach          | When to use                      |
# +-------------------+----------------------------------+
# | Manual            | Learning / exams / understanding |
# |                   | the math behind the formulas     |
# +-------------------+----------------------------------+
# | statistics module | Real projects — clean, tested,   |
# |                   | handles edge cases for you       |
# +-------------------+----------------------------------+
# | math module       | When you need precise float math |
# |                   | (fsum) or sqrt / log / trig      |
# +-------------------+----------------------------------+
