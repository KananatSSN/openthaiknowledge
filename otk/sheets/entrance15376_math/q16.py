"""ข้อ 16 — g(x) = √x, so the ranges are [0, ∞) and [k, ∞).

``check`` marks which values each function reaches."""
PARAMS = {'k': 1}
ANSWER = '[0, 1)'
VARIANTS = [{'k': 2}, {'k': 4}]


def solve(k=1):
    return f'[0, {k})'


def check(k=1):
    ys = [i / 4 for i in range(-20, 41)]
    # y = √(x + k) needs y ≥ 0 (x = y² − k); y = √x + k needs y − k ≥ 0
    out = [y for y in ys if y >= 0 and (y * y - k) + k == y * y and not y - k >= 0]
    assert out[-1] + 0.25 == k
    return f'[{out[0]:g}, {out[-1] + 0.25:g})'
