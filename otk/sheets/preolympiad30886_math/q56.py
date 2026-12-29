"""ข้อ 56 — (x + 1/x)² = 4 gives x + 1/x = 2, and 2³ − 3·2 = 2.

x² + 1/x² = c. ``check`` finds x."""
import math

PARAMS = {'c': 2}
ANSWER = 2
VARIANTS = [{'c': 7}, {'c': 14}, {'c': 23}]


def solve(c=2):
    s = math.sqrt(c + 2)
    return s ** 3 - 3 * s


def check(c=2):
    x = math.sqrt((c + math.sqrt(c * c - 4)) / 2)
    return x ** 3 + 1 / x ** 3
