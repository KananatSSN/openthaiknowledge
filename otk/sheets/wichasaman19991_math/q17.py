"""ข้อ 17 — (18·150 + 147 + 156)/20 = 3003/20 = 150.15 cm.

``check`` averages the deviations from the old mean."""
from fractions import Fraction

PARAMS = {'n': 18, 'mean': 150, 'new': (147, 156)}
ANSWER = Fraction(15015, 100)
VARIANTS = [{'n': 28}, {'new': (140, 150, 170)}, {'mean': 162, 'new': (150,)}]


def solve(n=18, mean=150, new=(147, 156)):
    return Fraction(n * mean + sum(new), n + len(new))


def check(n=18, mean=150, new=(147, 156)):
    return mean + sum(Fraction(x - mean, n + len(new)) for x in new)
