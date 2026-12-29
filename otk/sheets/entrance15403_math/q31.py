"""ข้อ 31 — As printed 4 is (10 + log e) log ab, not 10 ln ab, so none is right. (The key has 4: it needs the exponent 10 ÷ log e.)
1 would add log x and log y; 2 is 10x; 3 is 1/√3.

``check`` tests numbers."""
from math import e, log, log10, sqrt

PARAMS = {'sign': '+'}                          # the exponent 10 + log e, or 10 ÷ log e
ANSWER = '5'
VARIANTS = [{'sign': '/'}]


def solve(sign='+'):
    return '5' if sign == '+' else '4'


def check(sign='+'):
    P = [(a, b) for a in (2, 5, 30) for b in (3, 40)]
    m = 10 + log10(e) if sign == '+' else 10 / log10(e)
    t = (all(abs(log10(log10(x * y)) - log10(log10(x)) - log10(log10(y))) < 1e-9 for x, y in P),
         all(abs(10 ** (1 + log10(x)) - 1 / x) < 1e-9 for x, y in P), abs((1 / sqrt(10)) ** log10(3) - sqrt(3)) < 1e-9,
         all(abs(m * log10(a) + m * log10(b) - 10 * log(a * b)) < 1e-9 for a, b in P))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or '5'
