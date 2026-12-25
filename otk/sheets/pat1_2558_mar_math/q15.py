"""ข้อ 15 — 88 men sat the test; 0.7x + 0.4(160 − x) = 88 gives x = 80 who passed, 30% of them women: 24.

``men``, ``men_pass`` and ``men_fail`` are the three percentages. ``check`` tries every number of people passing."""
from fractions import Fraction

PARAMS = {'n': 160, 'men': 55, 'men_pass': 70, 'men_fail': 40}
ANSWER = 24
VARIANTS = [{'n': 200}, {'men_fail': 50}, {'men_pass': 80, 'men_fail': 30}]


def solve(n, men, men_pass, men_fail):
    passed = Fraction(n * (men - men_fail), men_pass - men_fail)
    return passed * (100 - men_pass) / 100


def check(n, men, men_pass, men_fail):
    fits = [x for x in range(n + 1) if x * men_pass + (n - x) * men_fail == n * men]
    return Fraction(fits[0] * (100 - men_pass), 100) if len(fits) == 1 else None
