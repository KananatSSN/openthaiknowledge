"""ข้อ 9 — 3 · 40 = 5 · 24.

``check`` tries the volumes; p is the 5."""
PARAMS = {'p': 5}
ANSWER = 24
VARIANTS = [{'p': 4}]


def solve(p=5):
    return 120 // p


def check(p=5):
    return next(v for v in range(1, 121) if v * p == 3 * 40)

