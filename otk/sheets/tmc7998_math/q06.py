"""ข้อ 6 — I is the middle of CE, so EFI is half of CEF: 1/16; CHG is 1/8. Together 3/16.

``check`` uses coordinates; t is how far E is from A as a part of AB."""
from fractions import Fraction

PARAMS = {'t': (1, 2)}
ANSWER = 3 / 16
VARIANTS = [{'t': (1, 4)}]


def solve(t=(1, 2)):
    return (1 - t[0] / t[1]) / 8 + 1 / 8


def check(t=(1, 2)):
    def area(a, b, c):
        return abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) / 2
    half = Fraction(1, 2)
    e, f, h, g, c = (Fraction(*t), 0), (1, half), (0, half), (half, 1), (1, 1)
    i = (e[0] + (c[0] - e[0]) * half, half)                     # EC meets the line y = 1/2
    # with E moved, the first triangle is still EFI and the second CHG
    return float(area(e, f, i) + area(c, h, g))

