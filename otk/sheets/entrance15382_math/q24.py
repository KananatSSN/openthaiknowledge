"""ข้อ 24 — t + 1/t = 10/3 gives 3³ˣ = 3 or 1/3, so x = ±1/3 and log(2/3).

``check`` scans for the roots and compares with the options."""
from math import log10

PARAMS = {'total': 10 / 3}
ANSWER = '2'
VARIANTS = [{'total': 82 / 9}, {'total': 730 / 27}]


def _pick(v):
    a, b = log10(2), log10(3)
    return ', '.join(str(i) for i, o in enumerate((a + b, a - b, a * b, a / b), 1) if abs(o - v) < 1e-7) or 'ไม่มี'


def solve(total=10 / 3):
    t = (total + (total * total - 4) ** 0.5) / 2
    return _pick(log10(2 * log10(t) / log10(3) / 3))


def check(total=10 / 3):
    def f(x):
        return 3 ** (3 * x) + 3 ** (-3 * x) - total
    roots = []
    for lo, hi in ((-3.0, 0.0), (0.0, 3.0)):
        up = f(hi) > 0
        for _ in range(200):
            m = (lo + hi) / 2
            if (f(m) > 0) == up:
                hi = m
            else:
                lo = m
        roots.append(lo)
    return _pick(log10(sum(map(abs, roots))))
