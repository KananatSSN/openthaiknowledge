"""ข้อ 27 — EF is as long as AP: 81 + 9 = 90.

``check`` finds E and F on the bisector of AP; p is the 3."""
PARAMS = {'p': 3}
ANSWER = 90
VARIANTS = [{'p': 2}]


def solve(p=3):
    return 81 + p * p


def check(p=3):
    # A = (0, 9), P = (p, 0); points with equal distances to both
    def height(x):
        lo, hi = -99.0, 99.0
        for _ in range(200):
            y = (lo + hi) / 2
            lo, hi = (y, hi) if x * x + (y - 9) ** 2 > (x - p) ** 2 + y * y else (lo, y)
        return y
    return round(81 + (height(9) - height(0)) ** 2, 6)

