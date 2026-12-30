"""ข้อ 16 — x^r = A/(1 + A) and x^s = B/(1 + B), so C = AB/((1 + A)(1 + B) − AB) = AB/(1 + A + B).

``check`` compares the options for exact values p = x^r, q = x^s; inverse = True takes C = 1/(1 − x^(r + s))."""
from fractions import Fraction

PARAMS = {'inverse': False}
ANSWER = 'AB/(1 + A + B)'
VARIANTS = [{'inverse': True}]


def solve(inverse=False):
    # for C = 1/(1 − pq) the value is (1 + A)(1 + B)/(1 + A + B), not among the options
    return 'ไม่มี' if inverse else 'AB/(1 + A + B)'


def check(inverse=False):
    options = {'(A + B)/(1 + A + B − AB)': lambda a, b: (a + b) / (1 + a + b - a * b), 'AB/(1 + A + B − AB)': lambda a, b: a * b / (1 + a + b - a * b),
               '(A + B)/(1 + A + B)': lambda a, b: (a + b) / (1 + a + b), 'AB/(1 + A + B)': lambda a, b: a * b / (1 + a + b)}
    good = dict.fromkeys(options, True)
    for i, j in ((2, 5), (3, 7), (4, 11), (5, 3)):
        p, q = Fraction(1, i), Fraction(1, j)
        a, b, c = p / (1 - p), q / (1 - q), (1 if inverse else p * q) / (1 - p * q)
        for k, f in options.items():
            good[k] = good[k] and f(a, b) == c
    return ', '.join(k for k, ok in good.items() if ok) or 'ไม่มี'
