"""ข้อ 29 — e must be a multiple of 5, 4, 3 and 2, so the least is 60: (a, b, c, d, e) = (12, 15, 20, 30, 60) and
12 + 60 + 60 + 120 + 60 = 312.

``mult`` are the factors 5, 4, 3, 2 and ``weights`` the coefficients asked. ``check`` tries e = 1, 2, 3, …"""
from math import lcm

PARAMS = {'mult': (5, 4, 3, 2), 'weights': (1, 4, 3, 4, 1)}
ANSWER = 312
VARIANTS = [{'mult': (7, 4, 3, 2)}, {'weights': (1, 1, 1, 1, 1)}, {'mult': (6, 4, 3, 2)}]


def solve(mult, weights):
    e = lcm(*mult)
    return sum(w * e // m for w, m in zip(weights, (*mult, 1)))


def check(mult, weights):
    e = 1
    while any(e % m for m in mult):
        e += 1
    return sum(w * v for w, v in zip(weights, [e // m for m in mult] + [e]))
