"""ข้อ 8 — f and g need x > 0 and x ≠ 1, h only x > 0: D_f = D_g ≠ D_h.

``check`` tries to evaluate at sample numbers; shift is added to x inside the logarithm of g."""
from math import log

PARAMS = {'shift': 0}
ANSWER = 'D_f = D_g ≠ D_h'
VARIANTS = [{'shift': 1}]


def solve(shift=0):
    # g with 1/log(x + 1): x > −1, x ≠ 0
    return 'D_f = D_g ≠ D_h' if shift == 0 else 'D_f ≠ D_g และ D_g ≠ D_h'


def check(shift=0):
    def works(fn, x):
        try:
            fn(x)
        except (ValueError, ZeroDivisionError):
            return False
        return True
    rules = (lambda x: log(2564) / log(x), lambda x: 1 / (log(x + shift) / log(2564)), lambda x: log(x) / log(2564))
    f, g, h = ([works(r, k / 4) for k in range(-20, 40)] for r in rules)
    if f == g:
        return 'D_f = D_g = D_h' if g == h else 'D_f = D_g ≠ D_h'
    if g != h:
        return 'D_f ≠ D_g แต่ D_f = D_h' if f == h else 'D_f ≠ D_g และ D_g ≠ D_h'
    return 'D_f ≠ D_g แต่ D_g = D_h'
