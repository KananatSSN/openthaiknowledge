"""ข้อ 23 — as MWIT 2567 round 1 (8353), solved there: 1/a₁, …, 1/a₁₀ are in arithmetic progression from 1.4 to 3.4, so their sum is 10·(1.4 + 3.4)/2 = 24."""

from fractions import Fraction  # noqa: F401

from otk.sheets.mwit8353_math.q22 import check, solve  # noqa: F401

PARAMS = {'first': Fraction(7, 5), 'last': Fraction(17, 5), 'n': 10}
ANSWER = 24
VARIANTS = [{'n': 5}, {'first': Fraction(1, 1)}, {'last': Fraction(-2, 1), 'n': 7}]
