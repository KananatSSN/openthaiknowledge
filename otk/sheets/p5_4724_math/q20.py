"""ข้อ 20 — 6,800 g is 68 ขีด; at 31 baht a ขีด that costs 2,108 baht (option 1).

Each part is (amount, how many small units one of its unit holds). The answer is the cost in baht (gram count × price a ขีด ÷ 100). ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(6800, 31)], 'signs': [1], 'big': 100}
ANSWER = 2108
VARIANTS = [{'parts': [(4500, 31)]}, {'parts': [(6800, 25)]}, {'parts': [(1200, 45)]}]


def solve(parts=[(6800, 31)], signs=[1], big=100):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(6800, 31)], signs=[1], big=100):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
