"""ข้อ 10 — sin x > cos x on (π/4, 5π/4) and (9π/4, 13π/4) ≈ (7.07, 10.21): {8, 9, 10}.

``check`` compares the functions; swap = True asks for cos x > sin x."""
from math import cos, pi, sin

PARAMS = {'swap': False}
ANSWER = (8, 9, 10)
VARIANTS = [{'swap': True}]


def solve(swap=False):
    out = []
    for a in range(4, 9):
        if all(((x - pi / 4) % (2 * pi) < pi) != swap for x in (a, a + 1, a + 2)):
            out += [a, a + 1, a + 2]
    return tuple(out)


def check(swap=False):
    s = -1 if swap else 1
    return tuple(x for a in range(4, 9) if min(s * (sin(y) - cos(y)) for y in (a, a + 1, a + 2)) > 0 for x in (a, a + 1, a + 2))
