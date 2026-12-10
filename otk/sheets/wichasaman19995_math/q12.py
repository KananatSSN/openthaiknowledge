"""ข้อ 12 — on |z| = 1 the equation is z̄² + 2z̄³ + z + 2 = 0; times z³ it is (z + 2)(z³ + 1) = 0, so the
option that works is z = 1/2 + (√3/2)i, a cube root of −1.

The answer is the option that satisfies (z̄|z|)² + k z̄³ + z + k = 0. ``check`` keeps the options on
the unit circle whose cube is −1 (or z = −k)."""

import cmath
import math

OPTIONS = {
    '−1/2 − (√3/2)i': complex(-0.5, -math.sqrt(3) / 2),
    '−1/2 + (√3/2)i': complex(-0.5, math.sqrt(3) / 2),
    '1/2 + (√3/2)i': complex(0.5, math.sqrt(3) / 2),
    '1 − √3i': complex(1, -math.sqrt(3)),
    '1 + √3i': complex(1, math.sqrt(3)),
}
PARAMS = {'k': 2}
ANSWER = '1/2 + (√3/2)i'
VARIANTS = [{'k': 1}, {'k': 3}, {'k': 5}]


def solve(k=2):
    hits = [name for name, z in OPTIONS.items()
            if abs((z.conjugate() * abs(z)) ** 2 + k * z.conjugate() ** 3 + z + k) < 1e-9]
    return hits[0] if len(hits) == 1 else None


def check(k=2):
    hits = [name for name, z in OPTIONS.items()
            if (abs(abs(z) - 1) < 1e-12 and abs(z ** 3 + 1) < 1e-9) or cmath.isclose(z, -k)]
    return hits[0] if len(hits) == 1 else None
