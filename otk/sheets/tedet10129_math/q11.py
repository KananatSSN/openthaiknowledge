"""ข้อ 11 — 299 + 844 = 1,143; r is the last digit of the sum.

``check`` tries the digits."""
from itertools import product

PARAMS = {'r': 3}
ANSWER = 941
VARIANTS = [{'r': 1}]


def solve(r=3):
    b = (r - 9) % 10
    a = (4 - 4 - (9 + b) // 10) % 10
    c = (2 + 8 + (a + 4 + (9 + b) // 10) // 10) % 10
    return 100 * a + 10 * b + c


def check(r=3):
    fits = [100 * a + 10 * b + c for a, b, c in product(range(10), repeat=3) if 209 + 10 * a + 840 + b == 1040 + 100 * c + r]
    return fits[0] if len(fits) == 1 else None

