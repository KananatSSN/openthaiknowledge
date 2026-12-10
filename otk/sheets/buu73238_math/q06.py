"""ข้อ 6 — lim_{t→−1⁺}⟨(t² − 1)/(t + 1), eᵗ, sin(t + 1)/(t + 1)⟩ = ⟨−2, 1/e, 1⟩.

The answer is the limit vector. ``check`` evaluates near t = −1 from the right (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"t0": -1.0}
ANSWER = (-2.0, 1 / math.e, 1.0)
VARIANTS = [{"t0": 0.0}, {"t0": 2.0}, {"t0": -3.0}]
TOL = 1e-8


def solve(t0=-1.0):
    """Variants move t₀, with the third component sin(t − t₀)/(t − t₀)."""
    first = t0 - 1                                  # (t² − 1)/(t + 1) = t − 1 away from t = −1
    return (first, math.exp(t0), 1.0)


def check(t0=-1.0):
    return (near(lambda t: (t * t - 1) / (t + 1) if t != -1 else float("nan"), t0),
            near(math.exp, t0),
            near(lambda t: math.sin(t - t0) / (t - t0), t0))
