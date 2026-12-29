"""ข้อ 35 — b = a/(1 + a) is between 0 and 1: bˣ falls, so (1) is wrong and (2) right; ln b < 0 gives (3); log to the base b falls, so (4) is wrong.

``check`` tests several a."""
from math import log, sqrt

PARAMS = {'inside': True}                       # the base a/(1 + a), or (1 + a)/a
ANSWER = '(2), (3)'
VARIANTS = [{'inside': False}]


def solve(inside=True):
    return '(2), (3)' if inside else '(1), (2), (4)'


def check(inside=True):
    p, q = sqrt(2), sqrt(3)
    good = [True] * 4
    for a in (0.01, 0.5, 1, 3, 50):
        b = a / (1 + a) if inside else (1 + a) / a
        t = (b ** p < b ** q, p ** b < q ** b, log(b) / log(p) < log(b) / log(q), log(p) / log(b) < log(q) / log(b))
        good = [g and v for g, v in zip(good, t)]
    return ', '.join(f'({i})' for i, g in enumerate(good, 1) if g)
