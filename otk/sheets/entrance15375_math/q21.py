"""ข้อ 21 — 2ˣ5⁻ˣ3^(2x − 1) = (18/5)ˣ/3 = 6/5 gives x = 1.

``value`` is the number after log. ``check`` halves an interval of x."""
from math import log, log10

PARAMS = {'value': 1.2}
ANSWER = 1
VARIANTS = [{'value': 4.32}, {'value': 0.5}]


def solve(value=1.2):
    return log(3 * value) / log(18 / 5)


def check(value=1.2):
    lo, hi = -20.0, 20.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if log10(2 ** x * 5 ** -x / 3 ** (1 - 2 * x)) < log10(value) else (lo, x)
    return lo
