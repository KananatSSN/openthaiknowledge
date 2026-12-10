"""ข้อ 5 — the box clears the cake by 1.5 in at the sides and the lid: radius 2 + 1.5 = 3.5 and height 2.5 + 1.5 = 4, so
(22/7) × 12.25 × 4 = 154 in³.

The answer is the volume with π = 22/7. Lengths are in tenths of an inch. ``check`` adds the gaps step by step."""

from fractions import Fraction

PARAMS = {'d': 40, 'h': 25, 'gap': 15}
ANSWER = 154
VARIANTS = [{'gap': 25}, {'h': 45}, {'d': 60}]
NOTE = 'The gap is counted once in the height (above the cake, under the lid); a gap above and below gives 211.75, not a choice.'


def solve(d=40, h=25, gap=15):
    r = Fraction(d, 20) + Fraction(gap, 10)
    hh = Fraction(h + gap, 10)
    v = Fraction(22, 7) * r * r * hh
    return int(v) if v.denominator == 1 else float(v)


def check(d=40, h=25, gap=15):
    r = d / 20 + gap / 10
    hh = h / 10 + gap / 10
    v = 22 / 7 * r * r * hh
    return int(round(v)) if abs(v - round(v)) < 1e-9 else round(v, 9)
