"""ข้อ 16 — A = [0, 10] is infinite; B needs x ≥ 10 and 10x − x² ≥ 0, so B = {10}.

``check`` tests samples; swap = True writes √(10 − x) in the second equation."""
from math import sqrt

PARAMS = {'swap': False}
ANSWER = 'A อนันต์, B จำกัด'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    return 'A อนันต์, B อนันต์' if swap else 'A อนันต์, B จำกัด'


def check(swap=False):
    a = b = 0
    for k in range(-3000, 3001):
        x = k / 100
        a += abs(abs(x) * abs(x - 10) - (10 * x - x * x)) < 1e-9
        try:
            b += abs(sqrt(x) * sqrt(10 - x if swap else x - 10) - sqrt(10 * x - x * x)) < 1e-9
        except ValueError:
            continue
    return ', '.join(f"{n} {'อนันต์' if c > 100 else 'จำกัด'}" for n, c in (('A', a), ('B', b)))
