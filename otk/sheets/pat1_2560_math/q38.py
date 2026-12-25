"""ข้อ 38 — the numerator is 3ˣ(x − 3) and (x − 3)/(∛(x − 2) − 1) → 3, so the limit is 27 · 3 = 81.

The function is bˣ(x − c)/(∛(x − c + 1) − 1). ``check`` averages it close to c on both sides."""
import math

PARAMS = {'b': 3, 'c': 3}
ANSWER = 81
TOL = 1e-6
VARIANTS = [{'b': 2, 'c': 4}, {'b': 5, 'c': 2}, {'c': 1}]


def solve(b, c):
    return 3 * b ** c


def check(b, c):
    root = lambda t: math.exp(math.log(t) / 3)
    g = lambda x: (b ** x * x - c * b ** x) / (root(x - c + 1) - 1)
    h = 2e-5
    return (g(c + h) + g(c - h)) / 2
