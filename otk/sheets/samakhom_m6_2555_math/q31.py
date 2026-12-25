"""ข้อ 31 — a wave of period 2π has at most one zero in (0, π) unless it is 0 throughout: a = c and b = −√2·a, so a = −1, −2, −3.

``top`` is the 5 above b. The answer runs through the triples (a, b, c) in one row. ``check`` makes the expression vanish at x = 1 and x = 2."""
import math

PARAMS = {'top': 5}
ANSWER = (-1, math.sqrt(2), -1, -2, 2 * math.sqrt(2), -2, -3, 3 * math.sqrt(2), -3)
VARIANTS = [{'top': 2}, {'top': 4}, {'top': 9}]


def solve(top):
    out = []
    a = -1
    while -a * math.sqrt(2) < top:
        out += [a, -a * math.sqrt(2), a]
        a -= 1
    return tuple(out)


def check(top):
    q = math.pi / 4
    out = []
    for a in range(10, -20, -1):
        # b sin x + c sin(x + q) = −a sin(x − q) at x = 1 and x = 2
        p, r, u = math.sin(1), math.sin(1 + q), -a * math.sin(1 - q)
        s, t, v = math.sin(2), math.sin(2 + q), -a * math.sin(2 - q)
        d = p * t - r * s
        b, c = (u * t - r * v) / d, (p * v - u * s) / d
        if 1 < b < top:
            assert all(abs(a * math.sin(x - q) + b * math.sin(x) + c * math.sin(x + q)) < 1e-9 for x in (0.3, 1.5, 2.9))
            out += [a, b, c]
    return tuple(out)
