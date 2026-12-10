"""ข้อ 5 — the tank holds 336,000 cm³; the missing 35% is 117,600 cm³ = 117.6 L.

The answer is the litres. ``check`` works layer by layer."""

from fractions import Fraction

PARAMS = {'dims': (60, 70, 80), 'pct': 65}
ANSWER = 117.6
VARIANTS = [{'pct': 40}, {'dims': (50, 70, 80)}, {'pct': 90}]
TOL = 1e-9


def solve(dims=(60, 70, 80), pct=65):
    w, ln, h = dims
    return float(Fraction(w * ln * h * (100 - pct), 100 * 1000))


def check(dims=(60, 70, 80), pct=65):
    w, ln, h = dims
    full = sum(w * ln for _ in range(h))
    return round(full * (1 - pct / 100) / 1000, 9)
