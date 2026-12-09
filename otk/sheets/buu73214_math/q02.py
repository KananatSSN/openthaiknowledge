"""ข้อ 2 — ช่วงเพิ่ม/ลดของ f = 3x⁴ − 8x³ + 6: f′ = 12x²(x − 2) is negative on (−∞, 0) ∪ (0, 2) and positive on (2, ∞);
x = 0 does not change the sign, so f ลดบน (−∞, 2) และเพิ่มบน (2, ∞).

The answer is the merged intervals ((kind, left, right), …) with "-inf"/"inf" for unbounded ends. ``solve`` reads signs off the
factored f′ (x² ≥ 0, so the sign is that of 4a x + 3b); ``check`` samples a finite-difference slope between and beyond
numpy's critical points and merges equal neighbours.
"""

import math

from ._poly import critical, critical_numeric, slope

PARAMS = {"a": 3.0, "b": -8.0, "c": 6.0}
ANSWER = (("dec", "-inf", 2.0), ("inc", 2.0, "inf"))
VARIANTS = [{"b": 4.0}, {"a": 1.0, "b": -2.0}, {"a": -2.0, "b": 6.0}]
TOL = 1e-6


def _merge(pieces):
    pieces = [(k, "-inf" if lo == -math.inf else lo, "inf" if hi == math.inf else hi) for k, lo, hi in pieces]
    out = []
    for kind, lo, hi in pieces:
        if out and out[-1][0] == kind:
            out[-1] = (kind, out[-1][1], hi)
        else:
            out.append((kind, lo, hi))
    return tuple(out)


def solve(a=3.0, b=-8.0, c=6.0):
    cuts = [-math.inf, *critical(a, b), math.inf]
    pieces = []
    for lo, hi in zip(cuts, cuts[1:]):
        mid = (lo + hi) / 2 if math.isfinite(lo) and math.isfinite(hi) else (hi - 1 if math.isfinite(hi) else lo + 1)
        pieces.append(("inc" if 4 * a * mid + 3 * b > 0 else "dec", lo, hi))
    return _merge(pieces)


def check(a=3.0, b=-8.0, c=6.0):
    cuts = [-math.inf, *critical_numeric(a, b, c), math.inf]
    pieces = []
    for lo, hi in zip(cuts, cuts[1:]):
        x = (lo + hi) / 2 if math.isfinite(lo) and math.isfinite(hi) else (hi - 0.5 if math.isfinite(hi) else lo + 0.5)
        pieces.append(("inc" if slope(a, b, c, x) > 0 else "dec", lo, hi))
    return _merge(pieces)
