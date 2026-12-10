"""ข้อ 16 — y″ − 4y′ + 4y = tⁿe^{2t}, zero data (n = 3): Y = n!/(s − 2)^{n+3}, so y = n!/(n + 2)! t^{n+2}e^{2t} = t⁵e^{2t}/20.

The answer is (power, coefficient) = (5, 1/20). ``check`` integrates with RK4, divides by e^{2t}, fits t⁰…t⁸ with numpy and
keeps the one coefficient that is not zero.
"""

import math

import numpy as np

from otk.sheets._shared.calculus import sample, trajectory

PARAMS = {"n": 3}
ANSWER = (5, 0.05)
VARIANTS = [{"n": 0}, {"n": 1}, {"n": 2}]
TOL = 1e-6


def solve(n=3):
    return (n + 2, math.factorial(n) / math.factorial(n + 2))


def check(n=3):
    ts = sample(0.0, 1.0, 20)
    ys = trajectory(lambda t, s: [s[1], t ** n * math.exp(2 * t) + 4 * s[1] - 4 * s[0]], 0.0, [0.0, 0.0], ts, steps=200)
    coef = np.polynomial.polynomial.polyfit(ts, [y * math.exp(-2 * t) for t, y in zip(ts, ys)], 8)
    k = int(np.argmax(np.abs(coef)))
    return (k, float(coef[k]))
