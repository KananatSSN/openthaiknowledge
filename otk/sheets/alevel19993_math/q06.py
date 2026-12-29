"""ข้อ 6 — 3ˣ⁻²·2ˣ⁻² = 6ˣ⁻² > 1, so x > 2 and the set is (2, ∞).

The inequality is 3ˣ⁻ᵏ·2ˣ > 2ᵏ; the answer is the lower end. ``check`` halves an interval."""

PARAMS = {'k': 2}
ANSWER = 2
VARIANTS = [{'k': 1}, {'k': 3}, {'k': -1}]


def solve(k=2):
    return k


def check(k=2):
    lo, hi = -20.0, 20.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if 3 ** (mid - k) * 2 ** mid > 2 ** k else (mid, hi)
    return hi
