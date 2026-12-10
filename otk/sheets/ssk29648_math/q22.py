"""ข้อ 1.22 — sides s, s and s/2 add to 85: s = 34 inches.

The answer is the equal side. ``check`` tries lengths."""

from fractions import Fraction

PARAMS = {'wire': 85, 'f': (1, 2)}
ANSWER = 34
VARIANTS = [{'wire': 100}, {'wire': 70, 'f': (1, 3)}, {'wire': 70, 'f': (3, 2)}]


def solve(wire=85, f=(1, 2)):
    v = wire / (2 + Fraction(*f))
    return int(v) if v.denominator == 1 else float(v)


def check(wire=85, f=(1, 2)):
    for i in range(1, 10 ** 4):
        s = Fraction(i, 2)
        if 2 * s + s * f[0] / f[1] == wire:
            return int(s) if s.denominator == 1 else float(s)
    return None
