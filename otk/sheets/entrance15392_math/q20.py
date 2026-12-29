"""ข้อ 20 — 0 < log 7 < 1, so (log 7)ˣ falls; the bases √2, 2 and π are above 1.

``check`` compares values one step apart."""
from math import log10, pi, sqrt

PARAMS = {'n': 7}
ANSWER = '2'
VARIANTS = [{'n': 20}]


def solve(n=7):
    return '2' if 1 < n < 10 else 'ไม่มี'


def check(n=7):
    opts = (lambda x: sqrt(0.5) ** -x, lambda x: log10(n) ** x, lambda x: 0.5 ** -x, lambda x: pi ** x)
    return ', '.join(str(i) for i, f in enumerate(opts, 1) if all(f(x) > f(x + 1) for x in range(-6, 6))) or 'ไม่มี'
