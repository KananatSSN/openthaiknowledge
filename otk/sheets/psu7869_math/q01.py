"""ข้อ 1 — (987 + 654) ÷ 3 = 547 and 2 × (2567 − 2024) = 1086: 1633.

The answer is the sum. ``check`` adds digit by digit with exact fractions."""

from fractions import Fraction

PARAMS = {'a': 987, 'b': 654, 'y1': 2567, 'y0': 2024}
ANSWER = 1633
VARIANTS = [{'a': 990}, {'y0': 2000}, {'b': 657, 'y1': 2600}]


def solve(a=987, b=654, y1=2567, y0=2024):
    return (a + b) // 3 + 2 * (y1 - y0) if (a + b) % 3 == 0 else float(Fraction(a + b, 3) + 2 * (y1 - y0))


def check(a=987, b=654, y1=2567, y0=2024):
    v = Fraction(a + b) / 3 + 2 * (y1 - y0)
    return int(v) if v.denominator == 1 else float(v)
