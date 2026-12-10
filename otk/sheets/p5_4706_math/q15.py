"""ข้อ 15 — 150 cm − 1 m 28 cm = 22 cm = 0.22 m (option 4).

The answer is the difference in metres. ``check`` works in centimetres and splits the result."""

from fractions import Fraction

PARAMS = {'a_cm': 150, 'b_m': 1, 'b_cm': 28}
ANSWER = 0.22
VARIANTS = [{'b_cm': 35}, {'a_cm': 172}, {'a_cm': 205, 'b_m': 1, 'b_cm': 64}]


def solve(a_cm=150, b_m=1, b_cm=28):
    v = Fraction(a_cm - (100 * b_m + b_cm), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(a_cm=150, b_m=1, b_cm=28):
    d = a_cm - 100 * b_m - b_cm
    m, cm = divmod(d, 100)
    return m + cm / 100
