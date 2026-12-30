"""ข้อ 17 — Three full strips of 20 and (5 + 1)/16 of the triangle of 40.

``check`` cuts the field into thin strips; s is the 160."""
from fractions import Fraction

PARAMS = {'s': 160}
ANSWER = 75
VARIANTS = [{'s': 320}]


def solve(s=160):
    one = Fraction(2 * s, 16)
    return 3 * one + Fraction(6, 16) * 2 * one


def check(s=160):
    # lengths along the strips at the distance x from the left side (10 strips wide): full up to 6, then down to 0
    n, white, whole = 1000, 0.0, 0.0
    for k in range(10 * n):
        x = (k + 0.5) / n
        y = 1.0 if x < 6 else (10 - x) / 4
        whole += y / n
        white += y / n * (int(x) % 2)
    return round(s * white / whole, 6)

