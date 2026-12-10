"""ข้อ 16 — as MWIT 2567 round 1 (8353), solved there: scores 6 (1 student), 7 (2), none at 8, a at 9 and b at 10, mean 8.75: 20 + 9a + 10b = 8.75(3 + a + b) gives a + 5b = 25; the mode
and median 9 need a > b and the middle at 9, and the fewest students is a = 5, b = 4: 12."""

from fractions import Fraction  # noqa: F401

from otk.sheets.mwit8353_math.q19 import check, solve  # noqa: F401

PARAMS = {'mean': Fraction(35, 4)}
ANSWER = 12
VARIANTS = [{'mean': Fraction(17, 2)}, {'mean': Fraction(9, 1)}, {'mean': Fraction(43, 5)}]
