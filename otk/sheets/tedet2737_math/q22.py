"""ข้อ 22 — One reflection does not do, and every reflection turns the triangle over.

``check`` uses complex numbers; d is the way to the right in sides."""
from fractions import Fraction
from math import sqrt

PARAMS = {'d': 4}
ANSWER = 3
VARIANTS = [{'d': 0}]


def solve(d=4):
    start, goal = (Fraction(0), Fraction(1, 3)), (Fraction(2 * d), Fraction(-1, 3))
    now, steps = {start}, 0
    while goal not in now:
        new = set()
        for x, y in now:
            new |= {(x, 2 * c - y) for c in range(-2, 3)}                      # level mirrors
            for c in range(-3, 13, 2):                                       # slanting mirrors x − y = c and x + y = c
                t = x - y - c
                new.add((x - t * 3 / 2, y + t / 2))
                t = x + y - c
                new.add((x - t * 3 / 2, y - t / 2))
        now, steps = new, steps + 1
        if steps > 5:
            return None
    return steps


def check(d=4):
    w = complex(0.5, sqrt(3) / 2)
    start, goal = complex(0, -sqrt(3) / 6), complex(d, sqrt(3) / 6)
    mirrors = [(complex(0, k * sqrt(3) / 2), 1) for k in range(-2, 3)]
    mirrors += [(complex(k + 0.5, 0), u) for k in range(-2, 7) for u in (w, w.conjugate())]
    level = [start]
    for steps in range(1, 6):
        level = [p + ((z - p) / u).conjugate() * u for z in level for p, u in mirrors]
        if any(abs(z - goal) < 1e-9 for z in level):
            return steps

