"""ข้อ 4.3 (printed 4.2 ข) — inverses under addition mod 1: 0.25 ↦ 0.75 and 0.64 ↦ 0.36.

The answer is the two inverses. ``solve`` uses 1 − x; ``check`` solves x ∗ y = 0 by bisection on (0, 1) (x ∗ y = x + y − 1 there).
"""

from ._mod1 import op

PARAMS = {"xs": (0.25, 0.64)}
ANSWER = (0.75, 0.36)
VARIANTS = [{"xs": (0.5, 0.1)}, {"xs": (0.9, 0.333)}, {"xs": (0.01, 0.99)}]
TOL = 1e-12


def solve(xs=(0.25, 0.64)):
    return tuple(1 - x if x else 0.0 for x in xs)


def check(xs=(0.25, 0.64)):
    out = []
    for x in xs:
        lo, hi = 0.0, 1.0                               # x ∗ y wraps to x + y − 1 once x + y ≥ 1
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if x + mid < 1 else (lo, mid)
        y = hi
        out.append(y if op(x, y) < 1e-9 else None)
    return tuple(out)
