"""ข้อ 16 — The tangent at x = t meets the X axis at 2t − 3 = 5, so t = 4 and m = −1: 16m + 5 = −11.

``check`` asks for a line through (p, 0) that meets the curve once."""
PARAMS = {'p': 5}
ANSWER = -11
VARIANTS = [{'p': 7}]


def solve(p=5):
    t = (p + 3) / 2
    return -16 / (t - 3) ** 2 + 5


def check(p=5):
    # m(x − p)(x − 3) = 1 has one root: m²(p + 3)² = 4m(3pm − 1)
    def disc(m):
        return (m * (p + 3)) ** 2 - 4 * m * (3 * p * m - 1)
    lo, hi = -100.0, -1e-9
    assert disc(lo) > 0 > disc(hi)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if disc(m) > 0 else (lo, m)
    return round(16 * lo + 5, 9)
