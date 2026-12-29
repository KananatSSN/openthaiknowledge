"""ข้อ 7 — 745 − 22t = 42 + 15t gives t = 19 and 327 patients.

``check`` goes day by day."""
from fractions import Fraction

PARAMS = {'a': 745, 'b': 42, 'down': 22, 'up': 15}
ANSWER = 327
VARIANTS = [{'a': 708}, {'down': 23, 'a': 726}, {'b': 5}]


def solve(a=745, b=42, down=22, up=15):
    return b + up * Fraction(a - b, down + up)


def check(a=745, b=42, down=22, up=15):
    while a > b:
        a, b = a - down, b + up
    assert a == b
    return a
