"""ข้อ 23 — ก the root is |x² − 2x|, which differs from x² − 2x on (0, 1/10]; ข 2ˣ > 1 while the base is below 1, so the log is negative.

``check`` evaluates both on many x."""
from math import log, sqrt

PARAMS = {'top': 0.1, 'base_end': 1}
ANSWER = 'ข'
VARIANTS = [{'top': 0}, {'base_end': 2}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(top=0.1, base_end=1):
    return _label(top <= 0, base_end <= 1)


def check(top=0.1, base_end=1):
    xs = [-10 + (top + 10) * i / 1010 for i in range(1011)]
    first = all(abs(sqrt(max(x ** 4 - 4 * x ** 3 + 4 * x * x, 0)) - (x * x - 2 * x)) < 1e-6 for x in xs)
    us = [base_end * (i + 0.5) / 700 for i in range(700)]
    return _label(first, all(log(2 ** u) / log(u) < 0 for u in us))
