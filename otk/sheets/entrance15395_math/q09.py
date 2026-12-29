"""ข้อ 9 — With t = √(x² − 3x + 5): 2t² + 2t = 24, t = 3, so x² − 3x − 4 = 0 and the sum is 3.

``check`` bisects for the solutions."""
from math import sqrt

PARAMS = {'b': 3}                               # x² − bx throughout
ANSWER = 3
VARIANTS = [{'b': 4}]


def solve(b=3):
    return b


def check(b=3):
    def g(x):
        q = x * x - b * x + 5
        return 2 * q + 1 + 2 * sqrt(max(q, 0)) - 25
    s = 0
    for k in range(-400, 400):
        u, v = (k + 0.5) / 20, (k + 1.5) / 20
        if g(u) * g(v) < 0:
            for _ in range(80):
                m = (u + v) / 2
                u, v = (u, m) if g(u) * g(m) <= 0 else (m, v)
            s += u
    return s
