"""ข้อ 4.2 (printed 4.2 ก) — x ∗ y = x + y (mod 1) on [0, 1): x ∗ 0 = 0 ∗ x = x, so 0 is the identity.

A "show that" item; the answer records the identity. ``check`` searches a grid of [0, 1) for e with x ∗ e = e ∗ x = x at sample x.
"""

from ._mod1 import op

PARAMS = {"n": 1000}
ANSWER = 0.0
VARIANTS = [{"n": 10}, {"n": 64}, {"n": 4096}]
TOL = 1e-12
NOTE = "A 'show that' item; recorded as the identity."


def solve(n=1000):
    return 0.0


def check(n=1000):
    xs = (0.0, 0.25, 0.5, 0.875)
    found = [i / n for i in range(n) if all(abs(op(x, i / n) - x) < 1e-12 and abs(op(i / n, x) - x) < 1e-12 for x in xs)]
    return found[0] if len(found) == 1 else None
