"""ข้อ 13 — 3.1 and 2.7 kg. The answer is the option number.

``check`` counts the small parts of the scales; o is in millilitres."""
from fractions import Fraction

PARAMS = {'o': [3364, 3400, 3480, 3540, 3600]}
ANSWER = 3
VARIANTS = [{'o': [3400, 3480, 3540, 3600, 3364]}]


def solve(o=[3364, 3400, 3480, 3540, 3600]):
    return o.index(60 * Fraction(3100 + 2700, 100)) + 1


def check(o=[3364, 3400, 3480, 3540, 3600]):
    # a small part is 100 g
    parts = (3 * 10 + 1) + (2 * 10 + 7)
    return next(k for k, x in enumerate(o, 1) if x == sum(60 for _ in range(parts)))

