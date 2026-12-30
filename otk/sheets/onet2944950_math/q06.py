"""ข้อ 6 — 2w + w + 13 = 49 gives w = 12, and 12 · 25 = 300.

``check`` tries the widths; f is the 49."""
PARAMS = {'f': 49}
ANSWER = 300
VARIANTS = [{'f': 58}]


def solve(f=49):
    w = (f - 13) // 3
    return w * (w + 13)


def check(f=49):
    return next(w * n for w in range(1, 60) for n in range(1, 90) if n - w == 13 and w + n + w == f)

