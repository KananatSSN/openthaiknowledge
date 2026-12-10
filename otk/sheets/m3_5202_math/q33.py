"""ข้อ 33 — a hemisphere of radius 7 holds (2/3)(22/7)(343) = 2156/3 cm³ ≈ 0.719 L, about 0.7 L (option 4).

The answer is the volume in litres. ``check`` sums thin discs."""

from fractions import Fraction

PARAMS = {'d': 14, 'pi': '22/7'}
ANSWER = 0.7186666666666667
VARIANTS = [{'d': 28}, {'d': 21}, {'d': 42}]
TOL = 1e-6
NOTE = 'The answer is the unrounded volume; option 4 (0.7 L) is the nearest.'


def solve(d=14, pi='22/7'):
    v = Fraction(2, 3) * Fraction(pi) * Fraction(d, 2) ** 3 / 1000
    return int(v) if v.denominator == 1 else float(v)


def check(d=14, pi='22/7'):
    r = d / 2
    N = 100000
    v = sum((r * r - ((i + 0.5) / N * r) ** 2) * (r / N) for i in range(N)) * float(Fraction(pi)) / 1000
    return v
