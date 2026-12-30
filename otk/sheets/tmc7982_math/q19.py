"""ข้อ 19 — 0 ≤ 63 − x ≤ 25 gives [38, 63], and f(g(x)) = √(x − 38) runs over [0, 5]: 38 + 63 + 0 + 5 = 106.

``check`` tabulates the composition; c is the 63."""
from math import sqrt

PARAMS = {'c': 63}
ANSWER = 106
VARIANTS = [{'c': 40}]


def solve(c=63):
    return c - 25 + c + 0 + 5


def check(c=63):
    xs, ys = [], []
    for k in range(-400, 801):
        x = k / 8
        if c - x >= 0 and 25 - (c - x) >= 0:
            xs.append(x)
            ys.append(sqrt(25 - (c - x)))
    return min(xs) + max(xs) + min(ys) + max(ys)
