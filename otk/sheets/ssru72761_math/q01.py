"""ข้อ 1 — ((a + b + c)/3)² ≤ (a² + b² + c²)/3, i.e. (Σx/k)² ≤ Σx²/k for k = 3 numbers: the difference is Σ_{i<j}(x_i − x_j)²/k².

A proof item; the answer records the least value of Σx²/k − (Σx/k)² over the grid (0, at equal numbers). ``solve`` uses the
sum-of-squares identity; ``check`` evaluates the difference directly in exact arithmetic over every grid point in −3…3, step 1/2.
"""

from fractions import Fraction
from itertools import combinations, product

PARAMS = {"k": 3}
ANSWER = 0.0
VARIANTS = [{"k": 2}, {"k": 4}, {"k": 1}]
NOTE = "A proof; recorded as the least gap between the two sides over a grid of points (0, so the inequality holds and is sharp)."

GRID = [Fraction(i, 2) for i in range(-6, 7)]


def solve(k=3):
    pts = product(GRID[::3], repeat=k)
    return float(min(sum((a - b) ** 2 for a, b in combinations(p, 2)) / k ** 2 for p in pts))


def check(k=3):
    pts = product(GRID[::3], repeat=k)
    return float(min(sum(x * x for x in p) / k - (sum(p) / k) ** 2 for p in pts))
