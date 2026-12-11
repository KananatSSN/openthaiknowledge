"""ข้อ 14 — h(x) = 2ˣ − (2x − x²) is convex (h″ = (ln 2)² 2ˣ + 2 > 0), so it has at most two roots; its minimum is
positive (2x − x² ≤ 1 with equality only at x = 1, where 2ˣ = 2, and for x ≤ 0 the right side is ≤ 0 < 2ˣ), so there
are none.

The answer is the number of solutions of 2ˣ = bx − x². ``solve`` uses convexity: 0, 1 or 2 by the sign of
min h (found by ternary search); ``check`` counts sign changes on a fine grid."""

PARAMS = {'b': 2}
ANSWER = 0
VARIANTS = [{'b': 4}, {'b': 3}, {'b': 1}]


def _h(x, b):
    return 2 ** x - (b * x - x * x)


def solve(b=2):
    lo, hi = -50.0, 50.0
    for _ in range(300):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, m2) if _h(m1, b) < _h(m2, b) else (m1, hi)
    m = _h(lo, b)
    return 0 if m > 1e-12 else (1 if m > -1e-12 else 2)


def check(b=2):
    xs = [-30 + i / 1000 for i in range(60001)]
    vals = [_h(x, b) for x in xs]
    return sum(1 for u, v in zip(vals, vals[1:]) if (u > 0) != (v > 0))
