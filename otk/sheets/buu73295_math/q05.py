"""ข้อ 5 — ∫ eˣ(5 + eˣ)^n (n = 33) dx = (5 + eˣ)^{n+1}/(n + 1) = (5 + eˣ)³⁴/34 + C.

The answer is the coefficients on ((5 + eˣ)^{n+1}). ``check`` divides a Gauss quadrature value of the integral by the antiderivative's increment.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"n": 33}
VARIANTS = [{"n": 1}, {"n": 5}, {"n": 10}]
TOL = 1e-7


def solve(n=33):
    return (1 / (n + 1),)


def check(n=33):
    # one quadrature value against the claimed antiderivative's increment (a least-squares fit is ill-conditioned at ~1e29)
    a, b = 0.0, 0.5
    total = gauss(lambda x: math.exp(x) * (5 + math.exp(x)) ** n, a, b)
    return (total / ((5 + math.exp(b)) ** (n + 1) - (5 + math.exp(a)) ** (n + 1)),)

ANSWER = solve()
