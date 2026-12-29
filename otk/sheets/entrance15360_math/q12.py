"""ข้อ 12 — the false statement is number 3: x² − 2 has whole-number coefficients and the factor x − √2.

``linear`` replaces "coefficients" by a first-degree P(x), for which m is rational. The answer lists the false
statements. ``check`` looks for counterexamples among small polynomials."""
from cmath import sqrt
from math import isqrt

PARAMS = {'linear': False}
ANSWER = '3'
VARIANTS = [{'linear': True}]


def solve(linear=False):
    return 'ไม่มี' if linear else '3'


def check(linear=False):
    false = set()
    for a in range(0 if linear else 1, 1 if linear else 4):
        for b in range(1 if linear else -5, 6):
            for c in range(-5, 6):
                def P(x):
                    return a * x * x + b * x + c
                if linear:
                    roots = [-c / b]
                else:
                    d = b * b - 4 * a * c
                    roots = [(-b + s * sqrt(d)) / (2 * a) for s in (1, -1)]
                    if d > 0 and isqrt(d) ** 2 != d:
                        false.add(3)    # real roots with an irrational square root
                for z in roots:         # P(x) = (x − z)(a x + b + a z) + P(z), checked at x = 2
                    if abs(P(2) - (2 - z) * (2 * a + b + a * z)) > 1e-9:
                        false.add(1)
                    if abs(P(complex(z).conjugate())) > 1e-9:
                        false.add(2)
                for t in (-2, 1, 3):
                    if abs(P(5) - P(t) - (5 - t) * (5 * a + b + a * t)) > 1e-9:
                        false.add(4)
    return ', '.join(map(str, sorted(false))) or 'ไม่มี'
