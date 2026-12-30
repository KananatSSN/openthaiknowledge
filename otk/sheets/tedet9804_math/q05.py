"""ข้อ 5 — 7/7.

``check`` evens the values out; s is the 4 °C of Saturday."""
from fractions import Fraction

PARAMS = {'s': 4}
ANSWER = 1
VARIANTS = [{'s': 11}]


def solve(s=4):
    return Fraction(1 - 2 + 0 - 1 + 3 + 2 + s, 7)


def check(s=4):
    v = [1, -2, 0, -1, 3, 2, s]
    while max(v) - min(v) > 1:
        v[v.index(max(v))] -= 1
        v[v.index(min(v))] += 1
    return v[0] if len(set(v)) == 1 else None

