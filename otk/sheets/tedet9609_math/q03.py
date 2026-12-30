"""ข้อ 3 — 6 + 3 + 1 small triangles. The answer is the option number.

``check`` finds the areas from the cuts; H hexagon, T trapezium, R rhombus and S triangle."""
from fractions import Fraction

PARAMS = {'o': ['TRR', 'HTS', 'SHR', 'RRRH', 'HTR']}
ANSWER = 2
VARIANTS = [{'o': ['HTS', 'SHR', 'RRRH', 'HTR', 'TRR']}]


def solve(o=['TRR', 'HTS', 'SHR', 'RRRH', 'HTR']):
    part = {'H': Fraction(1), 'T': Fraction(1, 2), 'R': Fraction(1, 3), 'S': Fraction(1, 6)}
    return next(k for k, w in enumerate(o, 1) if sum(part[c] for c in w) == Fraction(5, 3))


def check(o=['TRR', 'HTS', 'SHR', 'RRRH', 'HTR']):
    # in sixths: trapezium half, triangle what the rhombus and trapezium leave
    sixths = {'H': 6, 'T': 3}
    sixths['R'] = 5 - sixths['T']
    sixths['S'] = 6 - 5
    return next(k for k, w in enumerate(o, 1) if sum(map(sixths.get, w)) == 10)

