"""ข้อ 19 — 1 − 4/g = 2/x − 1 gives g(x) = 2x/(x − 1), which is its own kind of fraction: g⁻¹(y) = y/(y − 2).

``check`` solves f(g) = (2 − x)/x directly, for g and for x."""
from fractions import Fraction as F

PARAMS = {'u': 2, 'v': -2}
ANSWER = 4.5
VARIANTS = [{'u': 3}, {'v': 6}]


def solve(u=2, v=-2):
    return F(2 * u, u - 1) + F(v, v - 2)


def check(u=2, v=-2):
    # (g − 4)/g = w ⇒ g = 4/(1 − w);  (2 − x)/x = w ⇒ x = 2/(1 + w)
    return 4 / (1 - F(2 - u, u)) + 2 / (1 + F(v - 4, v))
