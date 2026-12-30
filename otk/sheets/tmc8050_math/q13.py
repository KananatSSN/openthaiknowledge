"""ข้อ 13 — A is the whole interval (0, 10); B needs x > 10 and x < 10 at once and is empty: A is infinite, B finite.

``check`` tests sample numbers; swap = True writes log(10 − x) in the second equation."""
from math import log10

PARAMS = {'swap': False}
ANSWER = 'A อนันต์, B จำกัด'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    return 'A อนันต์, B อนันต์' if swap else 'A อนันต์, B จำกัด'


def check(swap=False):
    a = b = 0
    for k in range(-3000, 3001):
        x = k / 100 + 0.003
        inner = 10 * x - x * x
        if inner > 0 and abs(log10((x * x - 10 * x) ** 2) - 2 * log10(inner)) < 1e-9:
            a += 1
        other = 10 - x if swap else x - 10
        if x > 0 and other > 0 and inner > 0 and abs(log10(x) + log10(other) - log10(inner)) < 1e-9:
            b += 1
    return ', '.join(f"{n} {'อนันต์' if c > 100 else 'จำกัด'}" for n, c in (('A', a), ('B', b)))
