"""ข้อ 20 — shrimp 0.2 kg, crab 0.2 + 0.5 = 0.7 kg (5 ขีด = 0.5 kg), fish 1.4 kg: fish and crab weigh 2.1 kg (option 1).

The answer is fish + crab in kilograms (1 ขีด = 100 g). ``check`` works in grams."""

from fractions import Fraction

PARAMS = {'shrimp': 0.2, 'more_khit': 5, 'k': 2}
ANSWER = 2.1
VARIANTS = [{'shrimp': 0.4}, {'more_khit': 3}, {'shrimp': 0.3, 'more_khit': 8, 'k': 3}]


def solve(shrimp=0.2, more_khit=5, k=2):
    crab = Fraction(str(shrimp)) + Fraction(more_khit, 10)
    v = crab + k * crab
    return int(v) if v.denominator == 1 else float(v)


def check(shrimp=0.2, more_khit=5, k=2):
    crab_g = round(shrimp * 1000) + more_khit * 100
    fish_g = sum(crab_g for _ in range(k))
    kg, r = divmod(crab_g + fish_g, 1000)
    return kg + r / 1000
