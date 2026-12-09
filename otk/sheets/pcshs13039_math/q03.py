"""ข้อ 1.3 — x + y/z = 12 and y + x/z = 9 add to (x + y)(1 + 1/z) = 21; with (x + y)/z = 7, x + y = 14, z = 2, x = 10, y = 4:
x + y + z = 16.

The answer is x + y + z. ``check`` searches whole x, y, z."""

from fractions import Fraction

PARAMS = {'r1': 12, 'r2': 9, 'r': 7}
ANSWER = 16
VARIANTS = [{'r1': 10, 'r2': 11}, {'r': 4, 'r1': 10, 'r2': 6}, {'r': 4, 'r1': 12, 'r2': 12}]


def solve(r1=12, r2=9, r=7):
    s = r1 + r2 - r                      # x + y
    z = Fraction(s, r)
    # x + (s − x)/z = r1
    x = (r1 - s / z) / (1 - 1 / z)
    v = s + z
    assert x == int(x)
    return int(v) if v.denominator == 1 else float(v)


def check(r1=12, r2=9, r=7):
    for z in range(2, 60):
        for x in range(-200, 201):
            for y in [r * z - x]:
                if Fraction(x + y, z) == r and x + Fraction(y, z) == r1 and y + Fraction(x, z) == r2:
                    return x + y + z
    return None
