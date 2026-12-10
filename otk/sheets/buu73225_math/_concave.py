"""Concavity of a cubic f = c₃x³ + c₂x² + c₁x + c₀ (c₃ ≠ 0): f″ = 6c₃x + 2c₂ changes sign once, at x = −c₂/(3c₃).

``concavity`` reads (concave-down intervals, concave-up intervals, inflection point) off f″; ``concavity_numeric``
scans a numeric second derivative of f for its sign change and bisects it.
"""


def _f(c, x):
    return ((c[0] * x + c[1]) * x + c[2]) * x + c[3]


def concavity(c):
    xi = -c[1] / (3 * c[0])
    down, up = (("-inf", xi),), ((xi, "inf"),)
    if c[0] < 0:
        down, up = up, down
    return (down, up, (xi, _f(c, xi)))


def concavity_numeric(c):
    def d2(x, h=1e-3):
        return (_f(c, x + h) - 2 * _f(c, x) + _f(c, x - h)) / (h * h)

    lo, hi = -100.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if d2(lo) * d2(mid) > 0 else (lo, mid)
    xi = round((lo + hi) / 2, 9)
    left_up = d2(xi - 1) > 0
    down, up = (("-inf", xi),), ((xi, "inf"),)
    if left_up:
        down, up = up, down
    return (down, up, (xi, _f(c, xi)))
