"""ข้อ 29 — t² + 2at + a + 2 needs two different positive roots: −2 < a < −1. The answer is the option number.

``check`` counts the roots for many a; c is the 2 of a + 2."""
from math import sqrt

PARAMS = {'c': 2}
ANSWER = 3
VARIANTS = [{'c': 6}]


def solve(c=2):
    # a*a - a - c > 0, a < 0 and a > -c
    root = (1 - sqrt(1 + 4 * c)) / 2
    return 3 if (-c, root) == (-2, -1) else None


def check(c=2):
    def four(a):
        d = a * a - a - c
        return d > 0 and -a - sqrt(d) > 0
    test = (lambda a: a > -1, lambda a: a < 3, lambda a: -2 < a < -1, lambda a: -1 < a < 2, lambda a: 0 < a < 3)
    ok = [k for k, t in enumerate(test, 1) if all(t(i / 8) == four(i / 8) for i in range(-80, 81))]
    return ok[0] if len(ok) == 1 else None

