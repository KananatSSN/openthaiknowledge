"""ข้อ 6 — log c = log a · log b = log b^(log a), so c = b^(log a).

``depth`` = 2 is the number of logs on each letter. The answer lists the choices equal to c. ``check`` puts numbers in."""
import math

PARAMS = {'depth': 2, 'base': 10}
ANSWER = (4,)
VARIANTS = [{'depth': 1}, {'depth': 0}, {'base': 2}]


def solve(depth, base):
    return ({0: 1, 1: 2, 2: 4}[depth],)


def check(depth, base):
    good = [True] * 4
    for a, b in ((3, 5), (12, 7), (40, 2.5)):
        p, q = a, b
        for _ in range(depth):
            p, q = math.log(p, base), math.log(q, base)
        c = p + q
        for _ in range(depth):
            c = base ** c
        la = math.log(a, base)
        for i, v in enumerate((a + b, a * b, la ** b, b ** la)):
            good[i] &= abs(v - c) < 1e-6 * c
    return tuple(i for i, v in enumerate(good, 1) if v)
