"""ข้อ 68 — 9y² − 244y + 27 = 0 with y = 3ˣ: y = 27 or 1/9, so x = 3 or −2, both in [−3, 3].

``check`` scans for the roots; the answer lists them, k replaces 61."""
from math import log2

PARAMS = {'k': 61}
ANSWER = '−2, 3'
VARIANTS = [{'k': 21}]


def solve(k=61):
    root = (16 * k * k - 4 * 9 * 27) ** 0.5
    out = []
    for y in ((4 * k - root) / 18, (4 * k + root) / 18):
        x = next(n for n in range(-9, 10) if abs(3.0 ** n - y) < 1e-9)
        out.append(str(x).replace('-', '−'))
    return ', '.join(out)


def check(k=61):
    def f(x):
        return log2(9 ** (x + 1) + 15) - 2 - log2(k * 3 ** x - 3)
    xs = [i / 10 + 0.05 for i in range(-60, 60) if k * 3 ** (i / 10 + 0.05) > 3]
    roots = []
    for lo, hi in zip(xs, xs[1:]):
        if f(lo) * f(hi) < 0:
            up = f(hi) > 0
            for _ in range(80):
                x = (lo + hi) / 2
                lo, hi = (x, hi) if (f(x) < 0) == up else (lo, x)
            roots.append(lo)
    return ', '.join(f'{r:.0f}'.replace('-', '−') for r in roots)
