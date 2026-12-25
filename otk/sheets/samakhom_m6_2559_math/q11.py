"""ข้อ 11 — look at 1/z + z: it is also real when |z| = 1, so (1) is false; its real part is x(1 + 1/|z|²), so (2) is true.

``k`` = 1 multiplies z². The answer is ((1), (2)). ``check`` tests points on and off the circle |k||z|² = 1."""
import math

PARAMS = {'k': 1}
ANSWER = (False, True)
VARIANTS = [{'k': -1}, {'k': 0}, {'k': 2}]


def solve(k):
    # 1/z + kz has the parts x(1/r² + k) and y(k − 1/r²)
    return k <= 0, k >= 0


def check(k):
    good = [True, True]
    for r in (0.6, 1.0, 1.7, 1 / math.sqrt(abs(k) or 1)):
        for deg in range(1, 360):
            z = complex(r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))
            if abs(1 + k * z * z) < 1e-9:
                continue
            w = z / (1 + k * z * z)
            if abs(w.imag) < 1e-12 and abs(z.imag) > 1e-9:
                good[0] = False
            if abs(w.real) < 1e-12 and abs(w.imag) > 1e-9 and abs(z.real) > 1e-9:
                good[1] = False
    return tuple(good)
