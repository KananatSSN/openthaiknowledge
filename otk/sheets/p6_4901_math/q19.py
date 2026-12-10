"""ข้อ 19 — length = volume ÷ (width × height) = 12 ÷ 6 = 2 m (option 2).

The answer is the length. The item asks for the way to compute it; the answer records its value. ``check`` tries lengths in tenths."""

from fractions import Fraction

PARAMS = {'V': 12, 'w': '1.5', 'h': 4}
ANSWER = 2
VARIANTS = [{'V': 18}, {'h': 2}, {'V': 9, 'w': '2.5', 'h': 1.2}]
TOL = 1e-9


def solve(V=12, w='1.5', h=4):
    v = Fraction(str(V)) / (Fraction(str(w)) * Fraction(str(h)))
    return int(v) if v.denominator == 1 else float(v)


def check(V=12, w='1.5', h=4):
    return float(V) / (float(Fraction(str(w))) * float(Fraction(str(h))))
