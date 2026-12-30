"""ข้อ 26 — (x² + 5x + 5)²; for x = 20 the root is 505.

``check`` searches a and b and takes the root; n is the 21."""
from math import isqrt

PARAMS = {'n': 21}
ANSWER = 515
VARIANTS = [{'n': 11}]


def solve(n=21):
    x = n - 1
    return 10 + x * x + 5 * x + 5


def check(n=21):
    a, b = next((a, b) for a in range(12) for b in range(12)
                if all((x + 1) * (x + 2) * (x + 3) * (x + 4) + 1 == (x * x + a * x + b) ** 2 for x in range(5)))
    c = isqrt(n * (n + 1) * (n + 2) * (n + 3) + 1)
    return a + b + c

