"""ข้อ 13 — 86.4 cm = 864 mm shared among 4 bows is 216 mm each (option 3).

Each part is (amount, how many small units one of its unit holds). The answer is each bow's length in millimetres (864 mm ÷ 4). ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(86.4, 10)], 'signs': [1], 'big': 4}
ANSWER = 216
VARIANTS = [{'parts': [(72.8, 10)]}, {'parts': [(100, 10)]}, {'parts': [(58.4, 10)]}]


def solve(parts=[(86.4, 10)], signs=[1], big=4):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(86.4, 10)], signs=[1], big=4):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
