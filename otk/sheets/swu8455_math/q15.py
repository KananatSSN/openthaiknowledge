"""ข้อ 15 — KHL = ½ × 6 × HL = 24 gives HL = 8, JH = 13, JL = 21, so JKL = ½ × 21 × 6 = 63 (as the key does).

The answer is JKL's area. The printed data over-determine the triangle (a right angle at K would need 6² = 13 × 8), so the right angle
is not used. ``check`` tries HL."""

from fractions import Fraction

PARAMS = {'kh': 6, 'khl': 24, 'more': 5}
ANSWER = 63
VARIANTS = [{'khl': 30}, {'kh': 8, 'khl': 32}, {'more': 3}]
NOTE = 'As in the key, the right angle at K is not used.'


def solve(kh=6, khl=24, more=5):
    hl = Fraction(2 * khl, kh)
    v = Fraction(kh, 2) * (2 * hl + more)
    return int(v) if v.denominator == 1 else float(v)


def check(kh=6, khl=24, more=5):
    for i in range(1, 10 ** 4):
        hl = Fraction(i, 2)
        if kh * hl / 2 == khl:
            v = kh * (hl + hl + more) / 2
            return int(v) if v.denominator == 1 else float(v)
    return None
