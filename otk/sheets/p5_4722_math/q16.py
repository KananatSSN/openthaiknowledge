"""ข้อ 16 — sold for 35,400 baht at an 11% loss, the cost was (100/89) × 35,400 = 3,540,000/89 ≈ 39,775.28 baht (option 1). The answer is the value of that expression. A value that is not a whole number is recorded as (numerator, denominator) in lowest terms. The stem gives no rounding, so the exact value is kept. ``check`` confirms that 89% of the value is the sale price, then reduces by the greatest common factor."""

from fractions import Fraction

PARAMS = {'sale': 35400, 'p': 11}
ANSWER = (3540000, 89)
VARIANTS = [{'p': 15}, {'sale': 26700}, {'sale': 44000, 'p': 12}]


def solve(sale=35400, p=11):
    v = Fraction(sale * 100, 100 - p)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(sale=35400, p=11):
    top, bot = sale * 100, 100 - p
    g = max(d for d in range(1, bot + 1) if top % d == 0 and bot % d == 0)
    top, bot = top // g, bot // g
    assert top * (100 - p) == sale * 100 * bot
    return (top, bot) if bot != 1 else top
