"""ข้อ 50 — f′(a²) − f′(−a) = a⁶ + a³ = −¼, so a³ = −½ and f′(a) = −3/2.

``check`` finds a by halving where the integral is least and evaluates f′."""
from fractions import Fraction as F

PARAMS = {'k': 1}                               # f(x) = x⁴/4 − kx
ANSWER = F(-3, 2)
TOL = 1e-6
VARIANTS = [{'k': 2}, {'k': -3}]


def solve(k=1):
    return F(-1, 2) - k


def check(k=1):
    def total(a):
        n = 200                                 # ∫ of 3x² from −a to a², Simpson's rule
        h = (a * a + a) / n
        return sum(h / 6 * (3 * x * x + 12 * (x + h / 2) ** 2 + 3 * (x + h) ** 2) for x in (-a + i * h for i in range(n)))
    lo, hi = -1.0, -0.5                         # −¼ is the least value of the integral
    for _ in range(100):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, q) if total(p) < total(q) else (p, hi)
    a = (lo + hi) / 2
    assert abs(total(a) + 0.25) < 1e-9
    return a ** 3 - k
