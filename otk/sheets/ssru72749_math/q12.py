"""ข้อ 12 — a ∗ b = a·2ᵇ + b·3ᵃ: a ∗ 0 = a and 0 ∗ a = a, so the identity is 0.

The answer is the identity. ``check`` solves a ∗ e = a for e by bisection at a sample a and confirms e ∗ a = a at others.
"""

PARAMS = {"p": 2.0, "q": 3.0}
ANSWER = 0.0
VARIANTS = [{"p": 5.0}, {"q": 1.5}, {"p": 0.5, "q": 4.0}]
TOL = 1e-9


def solve(p=2.0, q=3.0):
    return 0.0


def check(p=2.0, q=3.0):
    def op(a, b):
        return a * p ** b + b * q ** a

    lo, hi = -1.0, 1.0
    a = 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if (op(a, mid) - a) * (op(a, lo) - a) > 0 else (lo, mid)
    e = (lo + hi) / 2
    if any(abs(op(x, e) - x) > 1e-9 or abs(op(e, x) - x) > 1e-9 for x in (-2.0, 0.5, 3.0)):
        return None
    return e + 0.0
