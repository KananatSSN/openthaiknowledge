"""ข้อ 29 — b = log_a c, so log_c a = 1/b.

``check`` puts numbers in."""
from math import log

PARAMS = {'swap': False}                        # log_c a, or log_a c
ANSWER = '4'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    return '2' if swap else '4'


def check(swap=False):
    ok = {'1', '2', '3', '4'}
    for a, b in ((2, 3), (5, 0.4), (1.5, 2)):
        c = a ** b
        v = log(c) / log(a) if swap else log(a) / log(c)
        for i, o in enumerate((c, b, log(c) / log(b) / b, 1 / b), 1):
            if abs(o - v) > 1e-9:
                ok.discard(str(i))
    return ', '.join(sorted(ok)) or '5'
