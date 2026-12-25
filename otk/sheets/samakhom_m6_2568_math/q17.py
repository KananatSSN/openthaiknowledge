"""ข้อ 17 — AB, CD and AC lie in one plane when 21 + 3a = 0: a = −7 and a² = 49.

``bz`` and ``dz`` are the heights 3 and 4 of B and D. ``solve`` uses the box product; ``check`` finds where the lines cross seen from above."""
from fractions import Fraction

PARAMS = {'bz': 3, 'dz': 4}
ANSWER = 49
VARIANTS = [{'bz': 0}, {'dz': -1}, {'bz': 5, 'dz': 6}]


def solve(bz, dz):
    def box(a):
        (p, q, r), (s, t, u), (v, w, x) = (1, 5, bz - a), (1, -1, dz), (1, 2, -a)
        return p * (t * x - u * w) - q * (s * x - u * v) + r * (s * w - t * v)
    assert box(2) - 2 * box(1) + box(0) == 0              # a straight-line function of a
    return Fraction(-box(0), box(1) - box(0)) ** 2


def check(bz, dz):
    # (s, 5s) = (1 + t, 2 − t)
    s = Fraction(3, 6)
    t = s - 1
    assert 5 * s == 2 - t
    z = t * dz
    a = (z - s * bz) / (1 - s)                            # a + s(bz − a) = z
    return a * a
