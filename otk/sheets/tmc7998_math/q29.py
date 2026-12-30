"""ข้อ 29 — aₙ = 2aₙ₋₁ + 2aₙ₋₂ with a₀ = 1, a₁ = 3: 8, 22, 60, 164.

``check`` lists all rows; n is the 5."""
from itertools import product

PARAMS = {'n': 5}
ANSWER = 164
VARIANTS = [{'n': 4}]


def solve(n=5):
    a, b = 1, 3
    for _ in range(n - 1):
        a, b = b, 2 * (a + b)
    return b


def check(n=5):
    return sum('TT' not in ''.join(w) for w in product('TMC', repeat=n))

