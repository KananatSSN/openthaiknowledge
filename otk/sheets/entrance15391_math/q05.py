"""ข้อ 5 — x = 0 gives f(g(2)) = 6, so g(2) = f⁻¹(6) = 6/4.

``check`` uses f(y) = 2y/(y − 1)."""
PARAMS = {'c': 6}
ANSWER = 1.5
VARIANTS = [{'c': 4}, {'c': 12}]


def solve(c=6):
    return c / (c - 2)


def check(c=6):
    lo, hi = 1 + 1e-9, 1e6                      # f falls there
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 2 * m / (m - 1) > c else (lo, m)
    return lo
