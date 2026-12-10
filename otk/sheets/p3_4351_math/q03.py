"""ข้อ 3 — 5.5 kg − 4.5 kg = 1 kg = 10 ขีด (option 3).

The answer is the difference in ขีด (100 g). ``check`` works in grams."""

PARAMS = {'a': 5.5, 'b': 4.5}
ANSWER = 10
VARIANTS = [{'b': 3.7}, {'a': 6.2}, {'a': 2.4, 'b': 0.9}]


def solve(a=5.5, b=4.5):
    from fractions import Fraction
    v = (Fraction(str(a)) - Fraction(str(b))) * 10
    return int(v) if v.denominator == 1 else float(v)


def check(a=5.5, b=4.5):
    g = round(a * 1000) - round(b * 1000)
    return g // 100 if g % 100 == 0 else g / 100
