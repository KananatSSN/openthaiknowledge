"""ข้อ 8 — r(t) = ⟨t³, 3t², 6t⟩: r′ = ⟨3t², 6t, 6⟩, at t = 1 ⟨3, 6, 6⟩ of length 9: T(1) = ⟨1/3, 2/3, 2/3⟩.

The answer is T at t = t₀ (t₀ = 1). ``check`` differences r numerically and normalizes.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"t0": 1.0}
ANSWER = (1 / 3, 2 / 3, 2 / 3)
VARIANTS = [{"t0": 2.0}, {"t0": -1.0}, {"t0": 0.5}]
TOL = 1e-8


def solve(t0=1.0):
    v = (3 * t0 * t0, 6 * t0, 6.0)
    s = math.hypot(*v)
    return tuple(c / s for c in v)


def check(t0=1.0):
    comps = (lambda t: t ** 3, lambda t: 3 * t * t, lambda t: 6 * t)
    v = [deriv(f, t0) for f in comps]
    s = math.hypot(*v)
    return tuple(c / s for c in v)
