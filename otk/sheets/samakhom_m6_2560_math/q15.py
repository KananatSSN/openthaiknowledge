"""ข้อ 15 — the imaginary part of z − 1/z is y(1 + 1/|z|²), 0 only for y = 0: (1) is false; for z + 1/z it is y(1 − 1/|z|²): (2) is true.

``k`` is the 1 on top. The answer is ((1), (2)). ``check`` tests points on circles."""
import math

PARAMS = {'k': 1}
ANSWER = (False, True)
VARIANTS = [{'k': 2}, {'k': -1}, {'k': 0.25}]


def solve(k):
    return k < 0, k == 1 or k < 0


def check(k):
    first, second = False, True
    for r in (0.3, 0.8, 1.0, 1.3, 2.5, math.sqrt(abs(k))):
        for deg in range(1, 360):
            if deg != 180:
                z = complex(r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))
                first |= abs((z - k / z).imag) < 1e-12
                if abs((z + k / z).imag) < 1e-12:
                    second &= abs(r - 1) < 1e-9
    return first, second
