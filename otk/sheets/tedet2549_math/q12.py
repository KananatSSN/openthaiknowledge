"""ข้อ 12 — 160 − 6r = 2(160 − 18r) gives r = 16/3.

``check`` tries the rates; e is the 48 litres at the end."""
from fractions import Fraction

PARAMS = {'e': 48}
ANSWER = 21
VARIANTS = [{'e': 32}]


def solve(e=48):
    return (160 - e) / Fraction(160, 30)


def check(e=48):
    r = next(Fraction(k, 3) for k in range(1, 100) if 160 - 6 * Fraction(k, 3) == 2 * (160 - 18 * Fraction(k, 3)))
    left, t = Fraction(160), 0
    while left > e:
        left -= r
        t += 1
    return t if left == e else None

