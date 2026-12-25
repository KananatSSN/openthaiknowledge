"""ข้อ 12 — (1 + √6)/(2√3) = √(2/3) cos 30° + √(1/3) sin 30°, so the difference is 30° and its cotangent √3.

The first cosine is √``sq`` and the second (x + √y)/(z√w), ``second`` = (x, y, z, w). ``check`` uses arccos directly."""
import math
from fractions import Fraction

PARAMS = {'sq': Fraction(2, 3), 'second': (1, 6, 2, 3)}
ANSWER = math.sqrt(3)
VARIANTS = [{'sq': Fraction(1, 4), 'second': (0, 1, 1, 2)}, {'sq': Fraction(1, 2), 'second': (1, 3, 2, 2)},
            {'sq': Fraction(1, 5), 'second': (1, 1, 1, 5)}]


def solve(sq, second):
    x, y, z, w = second
    c = (x + math.sqrt(y)) / (z * math.sqrt(w))
    s = math.sqrt(1 - c * c)
    d, t = math.sqrt(sq), math.sqrt(1 - sq)
    return (d * c + t * s) / (t * c - d * s)


def check(sq, second):
    x, y, z, w = second
    return 1 / math.tan(math.acos(math.sqrt(sq)) - math.acos((x + math.sqrt(y)) / (z * math.sqrt(w))))
