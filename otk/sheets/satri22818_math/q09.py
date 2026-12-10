"""ข้อ 9 — shaded ½·10·a + ½·10·3a = 20a = 40 gives a = 2; BCE is 30 and ABEF is 100 − 10 − 30 = 60, twice BCE.

The answer is the ratio. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'s': 10, 'k': 3, 'f': (2, 5)}
ANSWER = 2
VARIANTS = [{'f': (1, 5)}, {'k': 1}, {'s': 20, 'f': (3, 10)}]


def solve(s=10, k=3, f=(2, 5)):
    a = Fraction(*f) * s * s / (Fraction(s, 2) * (1 + k))
    bce = Fraction(s * k, 2) * a
    v = (s * s - Fraction(s, 2) * a - bce) / bce
    return int(v) if v.denominator == 1 else float(v)


def check(s=10, k=3, f=(2, 5)):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    for i in range(1, 1000):
        a = i / 100
        A, B, C, D = (0, s), (s, s), (s, 0), (0, 0)
        Fp, E = (a, 0), (s - k * a, 0)
        if abs(shoe([A, D, Fp]) + shoe([B, C, E]) - f[0] / f[1] * s * s) < 1e-9:
            v = shoe([A, B, E, Fp]) / shoe([B, C, E])
            return int(round(v)) if abs(v - round(v)) < 1e-9 else v
    return None
