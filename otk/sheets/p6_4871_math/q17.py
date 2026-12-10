"""ข้อ 17 — half of 2 × 3.14 × 6.5 plus the diameter 13 is 33.41 m (option 4).

The answer is the semicircle's perimeter. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` sums small chords."""

from fractions import Fraction

PARAMS = {'r': '6.5', 'pi': '3.14'}
ANSWER = 33.41
VARIANTS = [{'r': '5'}, {'r': '10.5'}, {'r': '2'}]
TOL = 1e-6


def solve(r='6.5', pi='3.14'):
    v = Fraction(pi) * Fraction(r) + 2 * Fraction(r)
    return int(v) if v.denominator == 1 else float(v)


def check(r='6.5', pi='3.14'):
    import math
    r_ = float(Fraction(r))
    N = 100000
    pts = [(r_ * math.cos(math.pi * i / N), r_ * math.sin(math.pi * i / N)) for i in range(N + 1)]
    return sum(math.dist(pts[i], pts[i + 1]) for i in range(N)) * float(Fraction(pi)) / math.pi + 2 * r_
