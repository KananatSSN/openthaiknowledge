"""ข้อ 10 — B7 has 117.2 cm² and B8 has 58.6 cm².

``check`` halves the longer side each time; t is the target."""
from fractions import Fraction

PARAMS = {'t': 100}
ANSWER = 7
VARIANTS = [{'t': 200}]


def solve(t=100):
    area = Fraction(103 * 1456, 10)
    return min(range(1, 20), key=lambda k: abs(area / 2 ** k - t))


def check(t=100):
    a, b = 103.0, 145.6
    gaps = [abs(a * b - t)]
    while a * b > t / 4:
        a, b = sorted((a, b / 2))
        gaps.append(abs(a * b - t))
    return gaps.index(min(gaps))

