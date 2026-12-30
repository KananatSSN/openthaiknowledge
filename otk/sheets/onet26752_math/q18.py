"""ข้อ 18 — a = 1/2, any a > b and x = −3 disprove 1 to 3; √y > 1 means y > 1. The answer is the option number.

``check`` looks for counterexamples among fractions; u is the bound for y in option 4."""
from fractions import Fraction
from math import sqrt

PARAMS = {'u': 1}
ANSWER = 4
VARIANTS = [{'u': 2}]


def solve(u=1):
    return 4 if u <= 1 else None


def check(u=1):
    v = [Fraction(k, 10) for k in range(-50, 51)]
    ok = (all(a * a > a for a in v), all(1 - a > 1 - b for a in v for b in v if a > b), all(x > 2 for x in v if x * x > 4),
          all(y > u for y in range(100) if sqrt(y) > 1))
    return next((k for k, w in enumerate(ok, 1) if w), None)

