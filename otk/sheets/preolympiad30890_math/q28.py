"""ข้อ 28 — 4x − 3/4 < 3x − 3/2 gives x < −3/4, which only [−1, −0.5) contains values of.

4x − c < (6x − 3)/2; the answer lists the intervals with a solution. ``check`` samples points."""
from fractions import Fraction

PARAMS = {'c': Fraction(3, 4)}
ANSWER = 'ก'
VARIANTS = [{'c': Fraction(1)}, {'c': Fraction(5, 4)}, {'c': Fraction(9, 4)}]


def solve(c=Fraction(3, 4)):
    edge = c - Fraction(3, 2)
    return ', '.join(k for k, low in zip('กขคง', (-1, Fraction(-1, 2), 0, Fraction(1, 2))) if low < edge)


def check(c=Fraction(3, 4)):
    out = []
    for i, k in enumerate('กขคง'):
        points = [Fraction(-1) + Fraction(i, 2) + Fraction(j, 1000) for j in range(500)]
        if any(4 * x - c < (6 * x - 3) / 2 for x in points):
            out.append(k)
    return ', '.join(out)
