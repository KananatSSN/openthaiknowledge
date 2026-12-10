"""ข้อ 1 — sin A cos A = ((4/3)² − 1)/2 = 7/18 and (1 + tan²A)cot A = 1/(sin A cos A) = 18/7, so ก (a = 7, b = 18) is false;
sin² − sin cos + cos² = 1 − 7/18 = 11/18, so ข holds (option 2).

The answer is the option for statements ก and ข. ``check`` finds A numerically."""

from fractions import Fraction

PARAMS = {'s': (4, 3), 'ga': (7, 18), 'gb': (11, 18)}
ANSWER = 2
VARIANTS = [{'ga': (18, 7)}, {'gb': (7, 18)}, {'s': (5, 4), 'ga': (32, 9), 'gb': (23, 32)}]


def solve(s=(4, 3), ga=(7, 18), gb=(11, 18)):
    sc = (Fraction(*s) ** 2 - 1) / 2
    v = 1 / sc
    g1 = (v.numerator, v.denominator) == ga
    g2 = 1 - sc == Fraction(*gb)
    return {(True, False): 1, (False, True): 2, (True, True): 3, (False, False): 4}[(bool(g1), bool(g2))]


def check(s=(4, 3), ga=(7, 18), gb=(11, 18)):
    import math
    t = s[0] / s[1]
    f = lambda A: math.sin(A) + math.cos(A) - t
    lo, hi = 0.0, math.pi / 4
    for _ in range(200):
        m = (lo + hi) / 2
        if f(lo) * f(m) <= 0:
            hi = m
        else:
            lo = m
    A = lo
    v = (1 + math.tan(A) ** 2) / math.tan(A)
    g1 = abs(v - ga[0] / ga[1]) < 1e-9
    g2 = abs(math.sin(A) ** 2 - math.sin(A) * math.cos(A) + math.cos(A) ** 2 - gb[0] / gb[1]) < 1e-9
    return {(True, False): 1, (False, True): 2, (True, True): 3, (False, False): 4}[(bool(g1), bool(g2))]
