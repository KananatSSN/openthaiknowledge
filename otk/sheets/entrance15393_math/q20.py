"""ข้อ 20 — The logs unwind to x² − x + 4 = 6: a = −1, b = 2. f = 2⁻ˣ falls and g = log₃ x rises.

``check`` solves the nested equation by bisection and compares values of f and g."""
from math import log, sqrt

PARAMS = {'c': 4}
ANSWER = '4'
VARIANTS = [{'c': 6.1}]


def _pick(f_up, g_up):
    return {(True, True): '1', (False, False): '2', (True, False): '3', (False, True): '4'}[f_up, g_up]


def solve(c=4):
    d = sqrt(1 - 4 * (c - 6))
    a, b = (1 - d) / 2, (1 + d) / 2
    return _pick((b > 1) == (a > 0), b - a > 1)


def check(c=4):
    def g(x):
        t = log(sqrt(1 / (x * x - x + c))) / log(1 / 6)
        return log(log(t) / log(1 / 2)) / log(1 / 3)
    X = [0.5 + k / 397 for k in range(-3000, 3001)]
    X = [x for x in X if 1.01 < x * x - x + c < 35]
    r = []
    for u, v in zip(X, X[1:]):
        if v - u < 0.01 and g(u) * g(v) < 0:
            for _ in range(80):
                m = (u + v) / 2
                u, v = (u, m) if g(u) * g(m) <= 0 else (m, v)
            r.append(u)
    a, b = min(r), max(r)
    return _pick(b ** (a * 2) > b ** a, log(3) / log(b - a) > log(2) / log(b - a))
