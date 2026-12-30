"""ข้อ 29 — aₙ = 3aₙ₋₁ + 3aₙ₋₂ with a₀ = 1, a₁ = 4: 15, 57, 216, 819.

``check`` lists all rows; n is the 5."""
from itertools import product

PARAMS = {'n': 5}
ANSWER = 819
VARIANTS = [{'n': 4}]


def solve(n=5):
    a, b = 1, 4
    for _ in range(n - 1):
        a, b = b, 3 * (a + b)
    return b


def check(n=5):
    return sum('II' not in ''.join(w) for w in product('ITMC', repeat=n))

