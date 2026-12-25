"""ข้อ 28 — the three scores are all 45, a + b = 250 − 135 = 115, so a = 46 and b = 69. The variance is
(3·25 + 16 + 361)/5 = 90.4.

``old`` and ``new`` are the two means. ``check`` finds a by trying hundredths and uses the mean of squares."""
from fractions import Fraction

PARAMS = {'old': 45, 'new': 50, 'ratio': (2, 3)}
ANSWER = Fraction(452, 5)
VARIANTS = [{'new': 47}, {'ratio': (1, 4)}, {'old': 60, 'new': 58, 'ratio': (5, 6)}]


def solve(old, new, ratio):
    unit = Fraction(5 * new - 3 * old, sum(ratio))
    return (3 * (old - new) ** 2 + sum((r * unit - new) ** 2 for r in ratio)) / 5


def check(old, new, ratio):
    for k in range(1, 20000):
        a = Fraction(k, 100)
        b = a * ratio[1] / ratio[0]
        data = [old] * 3 + [a, b]
        if sum(data) == 5 * new:
            return sum(x * x for x in data) / 5 - Fraction(new) ** 2
    return None
