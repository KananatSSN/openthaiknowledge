"""ข้อ 6 — ① 768,215 + 721 × 351 = 1,021,286, not 1,011,286 (false); ② 4,392 ÷ 12 × 24 = 8,784 (true); ③ (7,653,100 − 6,972,511) × 2 =
1,361,178 (true): option 3.

The answer is the truth of ①, ②, ③. ``solve`` evaluates with integers; ``check`` with exact fractions left to right.
"""

from fractions import Fraction

PARAMS = {"claims": (1011286, 8784, 1361178)}
ANSWER = (False, True, True)
VARIANTS = [{"claims": (1021286, 8784, 1361178)}, {"claims": (1011286, 8785, 1361178)}, {"claims": (1021286, 183, 1361177)}]
NOTE = "① prints 7,68215 (a misplaced comma), read as 768,215."


def solve(claims=(1011286, 8784, 1361178)):
    vals = (768215 + 721 * 351, 4392 // 12 * 24, (7653100 - 6972511) * 2)
    return tuple(v == c for v, c in zip(vals, claims))


def check(claims=(1011286, 8784, 1361178)):
    vals = (Fraction(768215) + Fraction(721) * 351, Fraction(4392) / 12 * 24, (Fraction(7653100) - 6972511) * 2)
    return tuple(v == c for v, c in zip(vals, claims))
