"""ข้อ 26 — ab³ = b(2 + b) gives ab² = 2 + b: b = −1 with a = 1, b = 1 with a = 3, b = 2 with a = 1.

``check`` tests all twenty pairs."""
from itertools import product

PARAMS = {'c': 2}
ANSWER = '(1, -1), (1, 2), (3, 1)'
VARIANTS = [{'c': 1}, {'c': 3}]


def solve(c=2):
    out = []
    for b in (-2, -1, 1, 2):
        if (c + b) % (b * b) == 0 and 1 <= (c + b) // (b * b) <= 5:
            out.append(((c + b) // (b * b), b))
    return ', '.join(map(str, sorted(out)))


def check(c=2):
    return ', '.join(map(str, [(a, b) for a, b in product(range(1, 6), (-2, -1, 1, 2)) if b ** 3 * a - (c + b) * b == 0]))
