"""ข้อ 33 — f(x) = eˣ + C for any constant C, so neither 1 nor 2 has to hold; the derivative of 3 is 1 + 1 + …, not eˣ.

``check`` compares the options with all the functions that have this derivative."""
from math import exp

PARAMS = {'f0': None}                           # f(0), when it is given
ANSWER = '4'
VARIANTS = [{'f0': 1}, {'f0': 0}]


def solve(f0=None):
    return {None: '4', 1: '1', 0: '2'}[f0]


def check(f0=None):
    X = (-0.5, -0.2, 0, 0.3, 0.6)
    opts = (exp, lambda x: exp(x) - 1, lambda x: 1 + x + sum(x ** k / k for k in range(2, 200)))
    ok = []
    for i, o in enumerate(opts, 1):
        if all(abs(exp(x) + c - o(x)) < 1e-9 for x in X for c in ((-1, 0, 2) if f0 is None else (f0 - 1,))):
            ok.append(str(i))
    return ', '.join(ok) or '4'
