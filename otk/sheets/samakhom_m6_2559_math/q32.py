"""ข้อ 32 — the remainder is the value at 2, 64, so N − 2 divides 64: N = 1, 3, 4, 6, 10, 18 and 34. 7/50.

``top`` is the 50. ``check`` divides for each N."""
from fractions import Fraction

PARAMS = {'top': 50}
ANSWER = Fraction(7, 50)
VARIANTS = [{'top': 10}, {'top': 66}, {'top': 3}]


def solve(top):
    return Fraction(sum(1 <= 2 + s * 2 ** k <= top for k in range(7) for s in (1, -1)), top)


def check(top):
    return Fraction(sum(n != 2 and (n ** 5 + n ** 4 + n ** 3 + n * n + n + 2) % (n - 2) == 0 for n in range(1, top + 1)), top)
