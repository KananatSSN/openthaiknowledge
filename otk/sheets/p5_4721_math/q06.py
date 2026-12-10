"""ข้อ 6 — the elder son gets 70% of 270 rai and the younger 30%: 189 − 81 = 108 rai more (option 3).

The answer is p% − q% of the total. ``check`` works out both shares and subtracts."""

from fractions import Fraction

PARAMS = {'total': 270, 'p': 70, 'q': 30}
ANSWER = 108
VARIANTS = [{'total': 350}, {'p': 60, 'q': 40}, {'total': 440, 'p': 55, 'q': 45}]


def solve(total=270, p=70, q=30):
    v = Fraction(total * (p - q), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(total=270, p=70, q=30):
    a = sum(Fraction(total, 100) for _ in range(p))
    b = sum(Fraction(total, 100) for _ in range(q))
    v = Fraction(a - b)
    return int(v) if v.denominator == 1 else float(v)
