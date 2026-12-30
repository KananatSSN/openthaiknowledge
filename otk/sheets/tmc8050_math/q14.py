"""ข้อ 14 — st = s/t gives t = ±1; t = 1 is impossible and t = −1 gives s = 1/2, so tan(x − y) = (3/2)/(1/2) = 3.

``check`` searches fractions and measures the angles; op is the sign between x and y."""
from fractions import Fraction
from math import atan, tan

PARAMS = {'op': -1}
ANSWER = 3
VARIANTS = [{'op': 1}]


def solve(op=-1):
    s, t = 1 / 2, -1 * op
    return (s + t) / (1 - s * t)


def check(op=-1):
    values = [Fraction(n, d) for d in range(1, 7) for n in range(-20, 21) if n]
    found = {(s, t) for t in values for s in values if s + t == s * t == s / t}
    assert len(found) == 1
    s, t = found.pop()
    return round(tan(atan(s) + op * atan(t)), 9)
