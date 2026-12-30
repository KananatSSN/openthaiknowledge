"""ข้อ 19 — 46 · 46 tiles give 45 · 45 black leaves.

``check`` tries all rectangles; b is the number of black leaves."""
PARAMS = {'b': 2025}
ANSWER = 91
VARIANTS = [{'b': 36}]


def solve(b=2025):
    return min((m + 1) * (b // m + 1) for m in range(1, b + 1) if b % m == 0) - b


def check(b=2025):
    side = next(m for m in range(b, 0, -1) if m * m <= b and b % m == 0)
    return side + b // side + 1

