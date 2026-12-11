"""ข้อ 23 — equal z-scores: (m − 60)/8 = (s − 65)/6 with s = m + 2, so 6(m − 60) = 8(m − 63) and m = 72.

The answer is the maths score. ``check`` scans candidate scores for equal z-scores."""

from fractions import Fraction

PARAMS = {'m1': 60, 's1': 8, 'm2': 65, 's2': 6, 'gap': 2}
ANSWER = 72
VARIANTS = [{'gap': 3}, {'m2': 70, 's2': 4}, {'m1': 50, 's1': 10, 'm2': 55, 's2': 5, 'gap': 0}]


def solve(m1=60, s1=8, m2=65, s2=6, gap=2):
    # s2(x − m1) = s1(x + gap − m2)
    return Fraction(s1 * (gap - m2) + s2 * m1, s2 - s1)


def check(m1=60, s1=8, m2=65, s2=6, gap=2):
    hits = [Fraction(k, 100) for k in range(-100000, 100000)
            if (Fraction(k, 100) - m1) / s1 == (Fraction(k, 100) + gap - m2) / s2]
    return hits[0] if len(hits) == 1 else None
