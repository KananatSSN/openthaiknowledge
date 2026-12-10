"""ข้อ 47 — ขนาดความเร่งของ r(t) = ln t i + (1/t) j + e^{1−t} k ที่ t₀ = 1: r″ = ⟨−1/t², 2/t³, e^{1−t}⟩, length √6.

``check`` differentiates numerically.
"""

import math

PARAMS = {"t0": 1.0}
ANSWER = math.sqrt(6)
VARIANTS = [{"t0": 2.0}, {"t0": 0.5}, {"t0": 3.0}]
TOL = 1e-5


def _r(t):
    return (math.log(t), 1 / t, math.exp(1 - t))


def solve(t0=1.0):
    return math.sqrt(1 / t0 ** 4 + 4 / t0 ** 6 + math.exp(2 * (1 - t0)))


def check(t0=1.0):
    h = 1e-4
    return math.sqrt(sum(v * v for v in ((a - 2 * b + c) / (h * h) for a, b, c in zip(_r(t0 + h), _r(t0), _r(t0 - h)))))
