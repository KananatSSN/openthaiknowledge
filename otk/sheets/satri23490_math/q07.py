"""ข้อ 7 — 22 m in 8 parts is 2.75 m; 7.48 wa = 14.96 m in 17 parts is 0.88 m: 1.87 m longer.

The answer is the difference. Lengths are in centimetres. ``check`` cuts with floats."""

from fractions import Fraction

PARAMS = {'jute': 2200, 'straw_wa': 748, 'a': 8, 'b': 17}
ANSWER = 1.87
VARIANTS = [{'a': 10}, {'b': 11}, {'jute': 3000}]
TOL = 1e-9


def solve(jute=2200, straw_wa=748, a=8, b=17):
    return float(Fraction(jute, 100 * a) - Fraction(straw_wa * 2, 100 * b))


def check(jute=2200, straw_wa=748, a=8, b=17):
    return round(jute / 100 / a - straw_wa / 100 * 2 / b, 9)
