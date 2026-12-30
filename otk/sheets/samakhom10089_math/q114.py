"""ข้อ 114 — The vertex is (1, 1) and a = 5/4, so the centre is (1, −1/4); (2, 3) gives b² = 25/144: 16(y + 1/4)² − 144(x − 1)² = 25.

``check`` tries both centres and whole coefficients; q is the y-coordinate of the second point."""
from fractions import Fraction

PARAMS = {'q': 3}
ANSWER = 144
VARIANTS = [{'q': 2}]


def solve(q=3):
    return float(16 * Fraction(4 * q + 1, 4) ** 2 - 25)


def check(q=3):
    found = []
    for centre in (Fraction(-1, 4), Fraction(9, 4)):
        assert 16 * (1 - centre) ** 2 == 25
        found += [n for n in range(1, 1000) if 16 * (q - centre) ** 2 - n * (2 - 1) ** 2 == 25]
    assert len(found) == 1
    return found[0]
