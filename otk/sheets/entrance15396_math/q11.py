"""ข้อ 11 — The sine repeats; the other three always rise or always fall.

``check`` looks for repeated values."""
from math import log10, pi, sin

PARAMS = {'n': 3}                               # −5xⁿ + 2
ANSWER = '3'
VARIANTS = [{'n': 2}]


def solve(n=3):
    return '3' if n % 2 else '3, 4'


def check(n=3):
    X = [k * pi / 12 for k in range(-36, 37)]
    rules = (lambda x: 4 * log10(x) if x > 0 else None, lambda x: 2 ** (2 * x), lambda x: sin(x) - 7, lambda x: -5 * x ** n + 2)
    ok = []
    for i, f in enumerate(rules, 1):
        v = [round(f(x), 9) for x in X if f(x) is not None]
        if len(set(v)) < len(v):
            ok.append(str(i))
    return ', '.join(ok)
