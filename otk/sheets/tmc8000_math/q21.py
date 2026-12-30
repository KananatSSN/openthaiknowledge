"""ข้อ 21 — 1/t = 1/(t + 6) + 1/(t + 1) + 1/(2t) gives 3t² + 7t − 6 = 0, t = 2/3 h; X and Y need 2t = 80 minutes.

``check`` bisects t; x is the 6 hours."""
PARAMS = {'x': 6}
ANSWER = 80
VARIANTS = [{'x': 16}]


def solve(x=6):
    # (t + x)(t + 1) = 2t(2t + x + 1): 3t² + (x + 1)t − x = 0
    t = (-(x + 1) + ((x + 1) ** 2 + 12 * x) ** 0.5) / 6
    return round(120 * t, 9)


def check(x=6):
    lo, hi = 1e-6, 100.0
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if 1 / (t + x) + 1 / (t + 1) + 1 / (2 * t) < 1 / t else (lo, t)
    return round(60 / (1 / (lo + x) + 1 / (lo + 1)), 6)
