"""ข้อ 4 — lim (x → ∞) (1 + e^(−qx))ˣ (q = 1): ln = x ln(1 + e^(−qx)) = ln(1 + e^(−qx))/(1/x), and by L'Hospital (or ln(1 + u) ~ u) this
behaves like xe^(−qx) → 0, so the limit is e⁰ = 1 (for q = 0 it is 2ˣ → +∞).

The answer is the limit. ``check`` evaluates x·ln(1 + e^(−qx)) at x = 10⁶ and 10⁸.
"""

import math

PARAMS = {"q": 1.0}
ANSWER = 1.0
VARIANTS = [{"q": 2.0}, {"q": 0.01}, {"q": 0.0}]
TOL = 1e-6


def solve(q=1.0):
    return 1.0 if q > 0 else "+inf"


def check(q=1.0):
    logs = [x * math.log1p(math.exp(-q * x)) for x in (1e6, 1e8)]
    return "+inf" if logs[-1] > 700 else round(math.exp(logs[-1]), 6)
