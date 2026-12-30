"""ข้อ 20 — Base 1 gives x = 3, −2 and exponent 0 gives x = 1, −1 (the base is −5 and −3); base −1 has no whole solution: four.

``check`` tests whole numbers exactly; c is the 5."""
from fractions import Fraction

PARAMS = {'c': 5}
ANSWER = 4
VARIANTS = [{'c': 1}]


def solve(c=5):
    good = set()
    for x in range(-100, 101):
        base, power = x * x - x - c, x * x - 1
        if base == 1 or base == -1 and power % 2 == 0 or power == 0 and base != 0:
            good.add(x)
    return len(good)


def check(c=5):
    count = 0
    for x in range(-12, 13):
        base, power = Fraction(x * x - x - c), x * x - 1
        if base == 0 and power <= 0:
            continue
        count += base ** power == 1
    return count
