"""ข้อ 53 — α = 10!/(4!6!) = 210 and β = 10!/(5!3!2!) · 3² = 22680; the mean is 11445.

``check`` chooses the factors one letter at a time."""
from math import comb, factorial

PARAMS = {'c': 3}
ANSWER = 11445
VARIANTS = [{'c': 2}]


def solve(c=3):
    alpha = factorial(10) // (factorial(4) * factorial(6))
    beta = factorial(10) // (factorial(5) * factorial(3) * factorial(2)) * c ** 2
    return (alpha + beta) / 2


def check(c=3):
    row = {(0, 0): 1}
    for _ in range(10):
        new = {}
        for (i, j), v in row.items():
            for key, w in (((i, j), c), ((i + 1, j), 1), ((i, j + 1), 1)):
                new[key] = new.get(key, 0) + v * w
        row = new
    return (comb(10, 6) + row[5, 3]) / 2
