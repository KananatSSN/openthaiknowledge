"""ข้อ 17 — the marked equal angles split ∠BCD's 78° into two equal parts at B, so ∠ABE = 39°; in right triangle ABE, ∠BAE = 51°.

The answer is ∠BAE. The figure is read as the transcript describes it. ``check`` sums the triangle's angles."""

from fractions import Fraction

PARAMS = {'bcd': 78, 'aeb': 90}
ANSWER = 51
VARIANTS = [{'bcd': 70}, {'bcd': 90}, {'bcd': 64}]
NOTE = "Read as ∠ABE = ∠BEF = ½∠BCD, as the transcript's figure description gives."


def solve(bcd=78, aeb=90):
    v = 180 - aeb - Fraction(bcd, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(bcd=78, aeb=90):
    t = next(t2 / 2 for t2 in range(1, 360) if t2 == bcd)
    v = 180 - aeb - t
    return int(v) if v == int(v) else v
