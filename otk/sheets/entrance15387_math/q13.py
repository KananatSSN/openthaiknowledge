"""ข้อ 13 — 2 · 3/2 · 4/3 ⋯ (n + 1)/n = n + 1, and log(n + 1) = f(n).

``check`` adds the logarithms for several n."""
from math import log10

PARAMS = {'start': 1}                           # the sum begins with f(1/start)
ANSWER = '2'
VARIANTS = [{'start': 2}]


def solve(start=1):
    # from f(1/2) on the product is (n + 1)/2
    return '2' if start == 1 else 'ไม่มี'


def check(start=1):
    left = {1, 2, 3, 4}
    for n in (5, 9, 40):
        s = sum(log10(1 + 1 / k) for k in range(start, n + 1))
        left &= {i for i, x in enumerate((n + 1, n, 1 / n, 1 / (n + 1)), 1) if abs(log10(1 + x) - s) < 1e-9}
    return ', '.join(map(str, sorted(left))) or 'ไม่มี'
