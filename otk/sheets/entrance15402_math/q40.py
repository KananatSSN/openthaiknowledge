"""ข้อ 40 — e^(ln x) = x = ln eˣ wherever ln x has a value. x ln x < 0 at x = ½, eˣ/x < 0 at x = −1, 4 is no rule of logarithms,
and ln 4/4 = ln 2/2, so 5 fails at x = 4. (The key has 5.)

``check`` tests numbers, and looks for a second root in 5."""
from math import exp, log, log10

PARAMS = {'k': 2}                               # ln x/x = ln k/k gives x = k
ANSWER = '3'
VARIANTS = [{'k': 1}]


def solve(k=2):
    return '3, 5' if k == 1 else '3'            # ln x/x takes a value twice when it is between 0 and 1/e


def check(k=2):
    X = [j / 4 for j in range(1, 60)]
    one = all(x * log(x) > 0 for x in X if x != 1)
    two = all(exp(x) / x > 0 for x in (-2, -1, 1, 2))
    three = all(abs(exp(log(x)) - log(exp(x))) < 1e-9 for x in X)
    a, b, c, d = 2, 5, 7, 3
    four = abs(log(b, a) / log(d, c) - log10(b - a) * log10(c - d)) < 1e-9
    five = [x for x in X if abs(log(x) / x - log(k) / k) < 1e-12] == [k]
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if v)
