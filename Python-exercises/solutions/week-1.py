# Exercise-1
# Ball drawing probability simulation
# Extended version with multiple approaches and advanced techniques

import random
import math
from collections import Counter
from itertools import combinations


# ============================================================
# APPROACH 1 — Basic (original solution)
# ============================================================

def create_hat():
    """Create a hat with 4 black, 4 red, and 4 blue balls.

    List multiplication trick:
      ["black"] * 4  creates  ["black", "black", "black", "black"]
    The + operator concatenates the three lists into one.
    """
    hat = ["black"] * 4 + ["red"] * 4 + ["blue"] * 4
    return hat


def draw_balls(hat, num_draws=3):
    """Draw balls from the hat WITHOUT replacement.

    random.sample() picks num_draws items from the list
    without putting them back (no duplicates from same position).
    This is different from random.choices() which draws WITH replacement.
    """
    drawn = random.sample(hat, num_draws)
    return drawn


def run_basic_simulation(num_experiments=1000):
    """Run the basic simulation and return the probability."""
    blue_count = 0

    for _ in range(num_experiments):
        hat = create_hat()
        drawn = draw_balls(hat, 3)
        num_blue = drawn.count("blue")
        if num_blue >= 2:
            blue_count += 1

    return blue_count / num_experiments


print("=== APPROACH 1: Basic Simulation ===")
prob1 = run_basic_simulation(1000)
print(f"Probability (2+ blue): {prob1:.4f}")

# Additional requirement: if between 0 and 1, print 1
if 0 < prob1 < 1:
    print("Output: 1")
else:
    print(f"Output: {prob1}")
print()


# ============================================================
# APPROACH 2 — Using list comprehension + Counter
# ============================================================
# A more Pythonic and compact version using:
#   - List comprehension to run all experiments in one line
#   - Counter to analyze the results
#   - sum() with a generator expression for counting

def create_hat_comprehension():
    """Create the hat using a dict-based approach.

    This is more flexible — easy to change the number of balls
    per colour without editing multiple magic numbers.
    """
    ball_config = {"black": 4, "red": 4, "blue": 4}
    # Nested list comprehension:
    #   for each (colour, count) pair, repeat the colour 'count' times
    hat = [colour for colour, count in ball_config.items()
           for _ in range(count)]
    return hat


def count_blue_in_draw(hat, num_draws=3):
    """Draw and return the count of blue balls.

    Uses Counter from collections — it counts occurrences of
    each item in a list and returns a dict-like object.
    Counter(["blue", "red", "blue"]) -> Counter({"blue": 2, "red": 1})
    """
    drawn = random.sample(hat, num_draws)
    counts = Counter(drawn)
    return counts.get("blue", 0)


def run_comprehension_simulation(num_experiments=1000):
    """Run simulation using list comprehension.

    The entire experiment is a single sum() with a generator:
      sum(1 for _ in range(N) if condition)
    This counts how many times the condition is True.
    """
    hat = create_hat_comprehension()

    # Generator expression: for each experiment, draw and check
    # if blue count >= 2. sum() adds up all the True (=1) values.
    successes = sum(
        1 for _ in range(num_experiments)
        if count_blue_in_draw(hat) >= 2
    )
    return successes / num_experiments


print("=== APPROACH 2: List Comprehension + Counter ===")
prob2 = run_comprehension_simulation(1000)
print(f"Probability (2+ blue): {prob2:.4f}")
print()


# ============================================================
# APPROACH 3 — Exact probability (combinatorics, no randomness)
# ============================================================
# Instead of simulating, we can CALCULATE the exact probability
# using combinations (math.comb).
#
# The hat has 12 balls: 4 blue, 8 non-blue.
# We draw 3 balls without replacement.
#
# P(2+ blue) = P(exactly 2 blue) + P(exactly 3 blue)
#
# P(exactly k blue) = C(4,k) * C(8, 3-k) / C(12, 3)
#
# C(n, k) = "n choose k" = number of ways to pick k items from n

def exact_probability():
    """Calculate the EXACT probability using combinatorics.

    math.comb(n, k) returns the number of ways to choose
    k items from n items (binomial coefficient).

    Total ways to draw 3 from 12:  C(12, 3) = 220
    Ways to get exactly 2 blue:    C(4,2) * C(8,1) = 6 * 8 = 48
    Ways to get exactly 3 blue:    C(4,3) * C(8,0) = 4 * 1 = 4
    """
    total_balls = 12
    blue_balls = 4
    non_blue = total_balls - blue_balls
    draw_size = 3

    total_ways = math.comb(total_balls, draw_size)

    # Sum probabilities for k = 2 and k = 3 blue balls
    favourable = 0
    for k in range(2, draw_size + 1):
        # Ways to pick k blue AND (draw_size - k) non-blue
        ways = math.comb(blue_balls, k) * math.comb(non_blue, draw_size - k)
        favourable += ways

    probability = favourable / total_ways
    return probability, favourable, total_ways


print("=== APPROACH 3: Exact Combinatorics ===")
exact_prob, fav, total = exact_probability()
print(f"Favourable outcomes: {fav}")
print(f"Total outcomes:      {total}")
print(f"Exact probability:   {fav}/{total} = {exact_prob:.6f}")
print(f"As fraction:         {fav}/{total} "
      f"(simplified: {fav // math.gcd(fav, total)}"
      f"/{total // math.gcd(fav, total)})")
print()


# ============================================================
# APPROACH 4 — Brute force: enumerate ALL possible draws
# ============================================================
# Using itertools.combinations to generate every possible
# 3-ball draw and count which ones have 2+ blue.
# This verifies our combinatorics answer.

def brute_force_probability():
    """Generate ALL possible draws and count favourable ones.

    itertools.combinations(hat, 3) generates every unique
    combination of 3 balls from the hat.

    Since we have duplicate colours, we label balls uniquely:
    "blue_0", "blue_1", etc. so combinations treats each ball
    as a distinct item (like real physical balls).
    """
    # Create hat with unique labels (ball_0, ball_1, etc.)
    hat_labelled = []
    for colour, count in [("blue", 4), ("red", 4), ("black", 4)]:
        for i in range(count):
            hat_labelled.append(f"{colour}_{i}")

    total = 0
    favourable = 0

    for draw in combinations(hat_labelled, 3):
        total += 1
        # Count how many of the 3 drawn balls start with "blue"
        blue_count = sum(1 for ball in draw if ball.startswith("blue"))
        if blue_count >= 2:
            favourable += 1

    return favourable / total, favourable, total


print("=== APPROACH 4: Brute Force (all combinations) ===")
bf_prob, bf_fav, bf_total = brute_force_probability()
print(f"Favourable / Total: {bf_fav} / {bf_total}")
print(f"Probability: {bf_prob:.6f}")
print(f"Matches exact? {math.isclose(bf_prob, exact_prob)}")
print()


# ============================================================
# APPROACH 5 — Flexible simulation with callbacks
# ============================================================
# A more advanced, REUSABLE simulation function that accepts:
#   - Any hat configuration (dict)
#   - Any success condition (a function)
#   - Any number of draws and experiments
#
# This demonstrates: functions as arguments (callbacks),
# **kwargs, and lambda expressions.

def create_custom_hat(config):
    """Create a hat from a config dict.

    config = {"blue": 4, "red": 4, "black": 4}
    Returns: ["blue", "blue", ..., "red", "red", ..., "black", ...]
    """
    return [colour for colour, count in config.items()
            for _ in range(count)]


def simulate(hat_config, draw_size, num_experiments, success_condition):
    """A flexible Monte Carlo simulator.

    Parameters:
      hat_config:        dict like {"blue": 4, "red": 4, "black": 4}
      draw_size:         how many balls to draw each time
      num_experiments:   how many times to repeat
      success_condition: a FUNCTION that takes a list of drawn balls
                         and returns True/False

    The success_condition is a callback — we pass a function as
    an argument.  This makes simulate() reusable for ANY experiment.
    """
    hat = create_custom_hat(hat_config)
    successes = sum(
        1 for _ in range(num_experiments)
        if success_condition(random.sample(hat, draw_size))
    )
    return successes / num_experiments


print("=== APPROACH 5: Flexible Simulation ===")

# Original question: P(2+ blue in 3 draws from 12 balls)
hat_config = {"blue": 4, "red": 4, "black": 4}

# Using a lambda as the success condition:
# lambda drawn: ... is a one-line anonymous function
prob5 = simulate(
    hat_config=hat_config,
    draw_size=3,
    num_experiments=10000,
    success_condition=lambda drawn: drawn.count("blue") >= 2,
)
print(f"P(2+ blue):          {prob5:.4f}")

# Same function, different question: P(all 3 same colour)
prob_same = simulate(
    hat_config=hat_config,
    draw_size=3,
    num_experiments=10000,
    success_condition=lambda drawn: len(set(drawn)) == 1,
)
print(f"P(all same colour):  {prob_same:.4f}")

# Different question: P(no black balls drawn)
prob_no_black = simulate(
    hat_config=hat_config,
    draw_size=3,
    num_experiments=10000,
    success_condition=lambda drawn: "black" not in drawn,
)
print(f"P(no black):         {prob_no_black:.4f}")

# Different question: P(at least one of each colour)
prob_rainbow = simulate(
    hat_config=hat_config,
    draw_size=3,
    num_experiments=10000,
    success_condition=lambda drawn: len(set(drawn)) == 3,
)
print(f"P(one of each):      {prob_rainbow:.4f}")

# Different hat entirely: 6 red, 3 green, 1 gold — draw 2
prob_gold = simulate(
    hat_config={"red": 6, "green": 3, "gold": 1},
    draw_size=2,
    num_experiments=10000,
    success_condition=lambda drawn: "gold" in drawn,
)
print(f"P(gold in 2 draws from 10): {prob_gold:.4f}")
print()


# ============================================================
# APPROACH 6 — Results as a formatted report
# ============================================================
# Combining everything into a summary that runs all approaches
# and compares results side by side.

def print_comparison():
    """Run all approaches and print a comparison table."""
    random.seed(42)  # fixed seed for reproducible results

    results = {
        "Basic (1K)":         run_basic_simulation(1000),
        "Comprehension (1K)": run_comprehension_simulation(1000),
        "Basic (100K)":       run_basic_simulation(100000),
        "Exact (math)":       exact_probability()[0],
        "Brute force":        brute_force_probability()[0],
    }

    print("=== COMPARISON: All Approaches ===")
    print(f"{'Method':<25} {'Probability':>12} {'Error vs Exact':>15}")
    print("-" * 55)

    exact = results["Exact (math)"]
    for method, prob in results.items():
        error = abs(prob - exact)
        marker = " <-- exact" if error == 0 else ""
        print(f"{method:<25} {prob:>12.6f} {error:>15.6f}{marker}")


print_comparison()
print()


# ============================================================
# Final answer for the exercise
# ============================================================
print("=== FINAL ANSWER ===")
final_prob = run_basic_simulation(1000)
if 0 < final_prob < 1:
    print(1)
else:
    print(final_prob)
