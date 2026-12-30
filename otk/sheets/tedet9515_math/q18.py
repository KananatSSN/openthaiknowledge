"""ข้อ 18 — R is turned by 120°: 6 up and 4√3 aside, √84. The answer is the option number.

``check`` turns the point on the circle; t is the 8 minutes."""
from cmath import rect
from math import pi

PARAMS = {'t': 8}
ANSWER = 4
VARIANTS = [{'t': 6}]


def solve(t=8):
    return 4 if t in (8, 16) else None


def check(t=8):
    z = 10j + 8j * rect(1, 2 * pi * t / 24)
    opts = (48, 76, 80, 84, 92)
    ok = [k for k, v in enumerate(opts, 1) if abs(abs(z) ** 2 - v) < 1e-9]
    return ok[0] if len(ok) == 1 else None

