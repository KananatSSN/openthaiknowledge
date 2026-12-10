"""ข้อ 19 — ภาพฉาย R: 0 ≤ x ≤ c/p, 0 ≤ y ≤ (c − p x)/q, i.e. 0 ≤ x ≤ 1, 0 ≤ y ≤ 2 − 2x.

The answer is (x-limit, y-intercept, y-slope) = (1, 2, −2). ``check`` samples the shadow and reads
the x-extreme and the top of two columns by bisection.
"""

PARAMS = {"p": 6.0, "q": 3.0, "c": 6.0}
ANSWER = (1.0, 2.0, -2.0)
VARIANTS = [{"p": 2.0}, {"q": 1.0}, {"c": 12.0}]
TOL = 1e-9


def solve(p=6.0, q=3.0, c=6.0):
    return (c / p, c / q, -p / q)


def _edge(member, lo, hi):
    """Largest v in [lo, hi] with member(v), by bisection (member holds at lo)."""
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if member(mid) else (lo, mid)
    return (lo + hi) / 2


def check(p=6.0, q=3.0, c=6.0):
    xmax = _edge(lambda x: p * x <= c, 0.0, 10 * c)

    def top(x):
        return _edge(lambda y: p * x + q * y <= c, 0.0, 10 * c)

    x1, x2 = 0.2 * xmax, 0.6 * xmax
    slope = (top(x2) - top(x1)) / (x2 - x1)
    return (xmax, top(x1) - slope * x1, slope)
