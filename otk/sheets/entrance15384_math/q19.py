"""ข้อ 19 — log₅ 625 = 4, log₂ 4 = 2, and log₃ 2 = log 2/log 3.

``check`` evaluates and compares with the options."""
from math import log

PARAMS = {'n': 625}
ANSWER = '4'
VARIANTS = [{'n': 5 ** 8}, {'n': 5 ** 2}]


def solve(n=625):
    k = next(k for k in range(1, 30) if 5 ** k == n)
    return '4' if k == 4 else 'ไม่มี'


def check(n=625):
    v = log(log(log(n) / log(5)) / log(2)) / log(3) if n > 5 else 0
    options = (log(3) / log(2), 1 / (log(2) / log(3)), log(3) / log(2), log(2) / log(3))
    return ', '.join(str(i) for i, o in enumerate(options, 1) if abs(o - v) < 1e-9) or 'ไม่มี'
