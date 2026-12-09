"""ข้อ 7 — as MWIT 2567 round 1 (8353), solved there: x⁻⁵y³z^(1/3) / (√(x⁴)·y⁻⁸·z⁴) = x⁻⁷y¹¹z^(−11/3): ab/c = (−7)(11)/(−11/3) = 21 (option 2)."""

from fractions import Fraction  # noqa: F401

from otk.sheets.mwit8353_math.q10 import check, solve  # noqa: F401

PARAMS = {'num': (-5, 3, Fraction(1, 3)), 'den': (2, -8, 4)}
ANSWER = 21
VARIANTS = [{'num': (1, 1, 1)}, {'den': (3, 2, 1)}, {'num': (-5, 3, Fraction(1, 2)), 'den': (2, -8, 2)}]
