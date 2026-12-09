"""ข้อ 32 — 1000 balls, 28% white (280); adding w white makes 40%: (280 + w)/(1000 + w) = 0.4, so w = 200.

The answer is w. ``check`` adds balls one at a time."""

PARAMS = {'n': 1000, 'p0': 28, 'p1': 40}
ANSWER = 200
VARIANTS = [{'p1': 64}, {'n': 500}, {'p0': 10, 'p1': 25}]


def solve(n=1000, p0=28, p1=40):
    w0 = n * p0 / 100
    v = (p1 / 100 * n - w0) / (1 - p1 / 100)
    return round(v) if abs(v - round(v)) < 1e-9 else v


def check(n=1000, p0=28, p1=40):
    w0 = n * p0 // 100
    w = 0
    while (w0 + w) * 100 < p1 * (n + w):
        w += 1
    return w if (w0 + w) * 100 == p1 * (n + w) else None
