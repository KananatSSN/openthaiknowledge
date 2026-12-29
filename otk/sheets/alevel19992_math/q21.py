"""ข้อ 21 — x + y = 30 and 31x + 28y = 870 give 20 people in purchasing, who earn 20 · 28,000 = 560,000 baht.

``check`` tries every split of the staff."""
from fractions import Fraction

PARAMS = {'staff': 30, 'total': 870000, 'a': 31000, 'b': 28000}
ANSWER = 560000
VARIANTS = [{'total': 900000}, {'staff': 25, 'total': 730000}, {'a': 34000, 'total': 930000}]


def solve(staff=30, total=870000, a=31000, b=28000):
    return Fraction(staff * a - total, a - b) * b


def check(staff=30, total=870000, a=31000, b=28000):
    y, = [y for y in range(staff + 1) if (staff - y) * a + y * b == total]
    return y * b
