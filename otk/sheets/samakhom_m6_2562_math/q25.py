"""ข้อ 25 — the foci are the roots of p′(z) = 3z² + 21, so z² = −7 for both: −14.

``p`` is the 21 and ``q`` the 2562. ``check`` finds a, b, c, writes the ellipse through the three middle points and tests its foci."""
import cmath
import math
from fractions import Fraction

PARAMS = {'p': 21, 'q': 2562}
ANSWER = -14
TOL = 1e-6
VARIANTS = [{'p': 3, 'q': 10}, {'p': 6}, {'p': -9, 'q': 50}]


def solve(p, q):
    return Fraction(-2 * p, 3)


def check(p, q):
    size = q ** (1 / 3)
    Z = [size * complex(0.4, 0.9) ** k for k in range(3)]
    for _ in range(500):
        for i in range(3):
            z, others = Z[i], [Z[j] for j in range(3) if j != i]
            Z[i] = z - (z ** 3 + p * z - q) / ((z - others[0]) * (z - others[1]))
    a, b, c = Z
    P, Q = -a / 2, (b - c) / (2 * math.sqrt(3))           # the ellipse is P cos t + Q sin t; the centre is 0
    at = lambda t: P * math.cos(t) + Q * math.sin(t)
    for t, middle in ((0, (b + c) / 2), (2 * math.pi / 3, (c + a) / 2), (-2 * math.pi / 3, (a + b) / 2)):
        assert min(abs(at(t) - middle), abs(at(-t) - middle)) < 1e-6
    f = cmath.sqrt(P * P + Q * Q)
    sums = [abs(at(t / 5) - f) + abs(at(t / 5) + f) for t in range(32)]
    assert max(sums) - min(sums) < 1e-6
    return (2 * f * f).real
