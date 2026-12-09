"""ข้อ 14 — y″ − 2ry′ + r²y = k e^{rt}, zero data (r = −2, k = 3): Y = k/(s − r)³, so y = (k/2)t²e^{rt} = (3/2)t²e^{−2t}.

The answer is (power, coefficient) = (2, 3/2). ``check`` integrates with RK4, divides by e^{rt}, fits t⁰…t⁶ with numpy and
keeps the one coefficient that is not zero.
"""

import math

import numpy as np

from otk.sheets._shared.calculus import sample, trajectory

PARAMS = {"r": -2.0, "k": 3.0}
ANSWER = (2, 1.5)
VARIANTS = [{"r": 1.0}, {"k": -1.0}, {"r": 0.5, "k": 4.0}]
TOL = 1e-6


def solve(r=-2.0, k=3.0):
    return (2, k / 2)


def check(r=-2.0, k=3.0):
    ts = sample(0.0, 1.0, 16)
    ys = trajectory(lambda t, s: [s[1], k * math.exp(r * t) + 2 * r * s[1] - r * r * s[0]], 0.0, [0.0, 0.0], ts, steps=200)
    coef = np.polynomial.polynomial.polyfit(ts, [y * math.exp(-r * t) for t, y in zip(ts, ys)], 6)
    i = int(np.argmax(np.abs(coef)))
    return (i, float(coef[i]))
