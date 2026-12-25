"""ข้อ 6 — the first quotient is a, and tan(270° + A)/tan(90° − A) = −1, so a + 1 = 3 sec 300° = 6 and a = 5.

``k`` and ``deg`` are the 3 and 300°. ``check`` solves the printed equation for a at several A."""
import math

PARAMS = {'k': 3, 'deg': 300}
ANSWER = 5
VARIANTS = [{'k': 2}, {'deg': 120}, {'k': 4, 'deg': 45}]


def solve(k, deg):
    return k / math.cos(math.radians(deg)) - 1


def check(k, deg):
    out = []
    for A in (10, 33, 45, 71):
        s, t = (lambda d: math.sin(math.radians(d))), (lambda d: math.tan(math.radians(d)))
        rhs = k / math.cos(math.radians(deg))
        out.append((rhs + t(270 + A) / t(90 - A)) * s(180 + A) / s(-A))
    assert max(out) - min(out) < 1e-9
    return out[0]
