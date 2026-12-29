"""ข้อ 48 — y = k/3 is level and meets the sloping line once; 0.4x + 0.6y = k is parallel to the first.

The y coefficient 0.6 is ``b``; the answer lists the true statements. ``check`` counts solutions."""
from fractions import Fraction

PARAMS = {'b': Fraction(3, 5)}
ANSWER = 'i'
VARIANTS = [{'b': Fraction(1, 5)}, {'b': Fraction(-3, 5)}, {'b': Fraction(1)}]


def solve(b=Fraction(3, 5)):
    first = 2 != 0
    second = 2 * b - 3 * Fraction(2, 5) != 0
    return ', '.join(k for k, t in (('i', first), ('ii', second)) if t)


def check(b=Fraction(3, 5)):
    def unique(p, q, c, r, s, d):                # px + qy = c and rx + sy = d
        det = p * s - q * r
        if det == 0:
            return False
        x, y = Fraction(c * s - q * d) / det, Fraction(p * d - c * r) / det
        return p * x + q * y == c and r * x + s * y == d

    ks = [k for k in range(-9, 10) if k != 1]
    first = all(unique(-2, 1, -4, 0, 3, k) for k in ks + [1])
    second = all(unique(2, 3, 5, Fraction(2, 5), b, k) for k in ks)
    return ', '.join(k for k, t in (('i', first), ('ii', second)) if t)
