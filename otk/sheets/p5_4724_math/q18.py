"""ข้อ 18 — 3 ขีด 65 g + 512 g = 877 g = 0.877 kg (option 1).

Each part is (amount, how many small units one of its unit holds). The answer is the total in kilograms (1 ขีด = 100 g). ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(3, 100), (65, 1), (512, 1)], 'signs': [1, 1, 1], 'big': 1000}
ANSWER = 0.877
VARIANTS = [{'parts': [(3, 100), (65, 1), (712, 1)]}, {'parts': [(5, 100), (40, 1), (380, 1)]}, {'parts': [(8, 100), (5, 1), (650, 1)]}]


def solve(parts=[(3, 100), (65, 1), (512, 1)], signs=[1, 1, 1], big=1000):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(3, 100), (65, 1), (512, 1)], signs=[1, 1, 1], big=1000):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
