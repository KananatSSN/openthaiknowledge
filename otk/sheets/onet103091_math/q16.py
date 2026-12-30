"""ข้อ 16 — 71 − 9 · 7.5 = 3.5.

``check`` tries half points; s is the 71."""
PARAMS = {'s': 71}
ANSWER = 3.5
VARIANTS = [{'s': 70}]


def solve(s=71):
    return s - 67.5


def check(s=71):
    return next(k / 10 for k in range(101) if abs((s - k / 10) / 9 - 7.5) < 1e-9)

