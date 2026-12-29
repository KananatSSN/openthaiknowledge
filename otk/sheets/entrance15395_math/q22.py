"""ข้อ 22 — log|x| = 0 at x = 1 and −1. In 1 there are 3 crossings, in 3 the curves cross, in 4 x = −1.

``check`` counts sign changes."""
from math import log10

PARAMS = {'absolute': True}                     # log|x|, or log x
ANSWER = '2'
VARIANTS = [{'absolute': False}]


def solve(absolute=True):
    return '2' if absolute else 'ไม่มี'


def check(absolute=True):
    def crossings(f, X):
        v = [f(x) for x in X]
        return sum(a * b < 0 for a, b in zip(v, v[1:]))
    R = [(k + 0.37) / 50 for k in range(-500, 500)]
    P = [x for x in R if x > 0]
    M = [x for x in R if x < 0]
    n2 = crossings(log10, P) + (crossings(lambda x: log10(-x), M) if absolute else 0)
    t = (crossings(lambda x: 2 ** x - x * x, R) == 1, n2 > 1,
         crossings(lambda x: 2 ** abs(x) + 3 ** abs(x) - 3, R) == 0, crossings(lambda x: -log10(-x), M) == 0)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or 'ไม่มี'
