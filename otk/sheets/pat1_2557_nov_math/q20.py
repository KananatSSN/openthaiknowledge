"""ข้อ 20 — 1/9 + 1/27 + … = 1/6, so aₙ = 1/(2·3ⁿ) → 0 (ก), and the sum is (1/6)/(1 − ⅓) = ¼, not 0.75: only ก.

``a1`` is the first term and ``claim`` the 0.75. ``check`` adds 60 terms exactly."""
from fractions import Fraction

PARAMS = {'a1': Fraction(1, 6), 'claim': Fraction(3, 4)}
ANSWER = 'ก'
VARIANTS = [{'claim': Fraction(1, 4)}, {'a1': Fraction(1, 3)}, {'a1': Fraction(1, 2), 'claim': Fraction(1, 4)}]


def solve(a1, claim):
    limit = a1 - Fraction(1, 6)
    if limit:                                            # the terms do not tend to 0, so the series diverges
        return 'ไม่มี'
    return 'ก' + ('ข' if a1 / (1 - Fraction(1, 3)) == claim else '')


def check(a1, claim):
    a, total = Fraction(a1), Fraction(a1)
    for n in range(2, 61):
        a -= Fraction(1, 3 ** n)
        total += a
    tiny = Fraction(1, 10 ** 20)
    return ('ก' if abs(a) < tiny else '') + ('ข' if abs(a) < tiny and abs(total - claim) < tiny else '') or 'ไม่มี'
