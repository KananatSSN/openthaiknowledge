"""ข้อ 13 — 0.6 kg = 6 ขีด; at 9 baht a ขีด, (0.6 × 10) × 9 = 54 baht (option 2). The answer is the value of that number sentence.

Each part is (amount, how many small units one of its unit holds). The answer is the cost: kilograms × 10 ขีด × the price a ขีด. ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(0.6, 90)], 'signs': [1], 'big': 1}
ANSWER = 54
VARIANTS = [{'parts': [(1.2, 90)]}, {'parts': [(0.6, 120)]}, {'parts': [(2.5, 150)]}]


def solve(parts=[(0.6, 90)], signs=[1], big=1):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(0.6, 90)], signs=[1], big=1):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
