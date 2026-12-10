"""ข้อ 3 — ln x ≤ xᵖ for x ≥ 1 (p = 1/2): h = xᵖ − ln x has h′ = (pxᵖ − 1)/x, least at x* = (1/p)^(1/p) = 4 with h(4) = 2 − ln 4 = 2(1 − ln 2) > 0
(the MVT turns the sign of h′ into the monotonicity used).

A proof item; the answer records min h on [1, ∞) ((1 + ln p)/p, or h(1) = 1 when x* ≤ 1). ``check`` scans [1, 1000] and refines the
best bracket by ternary search.
"""

import math

PARAMS = {"p": 0.5}
ANSWER = 2 * (1 - math.log(2))
VARIANTS = [{"p": 1.0}, {"p": 0.25}, {"p": 1 / 3}]
TOL = 1e-6
NOTE = "A proof; recorded as the least value of xᵖ − ln x on x ≥ 1 (positive for p = 1/2, so the inequality holds)."


def solve(p=0.5):
    x = (1 / p) ** (1 / p)
    return 1.0 if x <= 1 else (1 + math.log(p)) / p


def check(p=0.5):
    def h(x):
        return x ** p - math.log(x)

    xs = [1 + i * 0.01 for i in range(99901)]
    i = min(range(len(xs)), key=lambda j: h(xs[j]))
    lo, hi = xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)]
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if h(a) < h(b) else (a, hi)
    return h((lo + hi) / 2)
