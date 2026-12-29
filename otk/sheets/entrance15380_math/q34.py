"""ข้อ 34 — the open first class has no midpoint, so no mean; the 25th of 50 falls 5/20 into 15–19: 14.5 + 1.25.

``check`` counts up to half on the cumulative line."""
from fractions import Fraction as F

PARAMS = {'freq': (2, 6, 12, 20, 10), 'open': True}
ANSWER = 'ไม่ได้, 15.75'
VARIANTS = [{'open': False}, {'freq': (2, 6, 16, 16, 10)}]


def solve(freq=(2, 6, 12, 20, 10), open=True):
    n, before = sum(freq), 0
    for i, f in enumerate(freq):
        if before + f >= F(n, 2):
            med = F(-1, 2) + 5 * i + 5 * (F(n, 2) - before) / f
            break
        before += f
    mean = 'ไม่ได้' if open else f'{float(F(sum(f * (2 + 5 * i) for i, f in enumerate(freq)), n)):g}'
    return f'{mean}, {float(med):g}'


def check(freq=(2, 6, 12, 20, 10), open=True):
    n = sum(freq)
    lo, hi = -0.5, 24.5
    for _ in range(100):
        x = (lo + hi) / 2
        below = sum(f * min(max((x + 0.5 - 5 * i) / 5, 0), 1) for i, f in enumerate(freq))
        lo, hi = (x, hi) if below < n / 2 else (lo, x)
    # move the first class's midpoint: the mean is known only if it cannot move
    means = {F(sum(f * m for f, m in zip(freq, (first, 7, 12, 17, 22))), n) for first in ((2, 0, -5) if open else (2,))}
    mean = f'{float(means.pop()):g}' if len(means) == 1 else 'ไม่ได้'
    return f'{mean}, {round(lo, 6):g}'
