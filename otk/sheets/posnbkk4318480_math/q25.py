"""ข้อ 25 — the same exam as posn2561_math item 25 (another scan, with handwritten solutions); solved there."""

from fractions import Fraction  # noqa: F401

from otk.sheets.posn2561_math.q25 import check, solve  # noqa: F401

PARAMS = {'dry_after_rain': Fraction(5, 6), 'dry_after_dry': Fraction(1, 2), 'gap': 2}
ANSWER = Fraction(1, 3)
VARIANTS = [{'gap': 1}, {'gap': 3}, {'dry_after_rain': Fraction(1, 3), 'dry_after_dry': Fraction(3, 4)}, {'dry_after_rain': Fraction(1, 2), 'dry_after_dry': Fraction(1, 2), 'gap': 4}, {'dry_after_rain': Fraction(1, 1), 'dry_after_dry': Fraction(0, 1), 'gap': 3}, {'dry_after_rain': Fraction(5, 6), 'dry_after_dry': Fraction(1, 2), 'gap': 6}]
