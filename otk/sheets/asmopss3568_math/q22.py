"""ข้อ 22 — z₁ = 4/(√3 + i) = 2 cis(−30°); the roots are at ±30°, 90°, 150°, 210°, 270°, so the sum is 2(4·½ + 2·1) = 8.

``check`` forms z = z₁⁶ and takes its sixth roots."""
from math import atan2, cos, hypot, pi, sin, sqrt

PARAMS = {'k': 4}
ANSWER = 8
VARIANTS = [{'k': 6}]


def solve(k=4):
    return k / 2 * (4 * 0.5 + 2 * 1)


def check(k=4):
    z = (k / complex(sqrt(3), 1)) ** 6
    r, t = hypot(z.real, z.imag) ** (1 / 6), atan2(z.imag, z.real)
    roots = [complex(r * cos((t + 2 * pi * j) / 6), r * sin((t + 2 * pi * j) / 6)) for j in range(6)]
    assert min(abs(w - k / complex(sqrt(3), 1)) for w in roots) < 1e-9
    return sum(abs(w.imag) for w in roots)
