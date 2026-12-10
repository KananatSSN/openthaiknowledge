"""ข้อ 1 — Σ(a + b)(b + c) = (a² + b² + c²) + 3(ab + bc + ca), so 6 + 3p = 21 and p = 5.

The answer is ab + bc + ca for a² + b² + c² = q and the sum of products T. ``check`` builds a real triple (a = b) and evaluates."""

from fractions import Fraction

PARAMS = {'q': 6, 'T': 21}
ANSWER = 5
VARIANTS = [{'T': 18}, {'q': 3, 'T': 12}, {'q': 9, 'T': 30}]
TOL = 1e-9


def solve(q=6, T=21):
    v = Fraction(T - q, 3)
    return int(v) if v.denominator == 1 else float(v)


def check(q=6, T=21):
    import math
    s = math.sqrt(q + 2 * (T - q) / 3)        # a + b + c
    # a = b, c = s - 2a:  2a^2 + (s - 2a)^2 = q
    A, B, C = 6.0, -4 * s, s * s - q
    a = (-B + math.sqrt(B * B - 4 * A * C)) / (2 * A)
    c = s - 2 * a
    assert abs((2 * a) * (a + c) + (a + c) ** 2 + (a + c) * (2 * a) - T) < 1e-9
    v = a * a + 2 * a * c
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
