"""ข้อ 25 — class mid-points 3, 8, 13, 18, 23 with counts 30, 25, 20, 20, 5: (90 + 200 + 260 + 360 + 115)/100 = 10.25.

The answer is the grouped mean. ``check`` codes the mid-points about an assumed mean."""

from fractions import Fraction

PARAMS = {'counts': (30, 25, 20, 20, 5), 'first': 1, 'width': 5}
ANSWER = Fraction(41, 4)
VARIANTS = [{'counts': (5, 20, 20, 25, 30)}, {'width': 10}, {'counts': (1, 2, 3), 'first': 10, 'width': 4}]


def solve(counts=(30, 25, 20, 20, 5), first=1, width=5):
    mids = [first + i * width + Fraction(width - 1, 2) for i in range(len(counts))]
    return sum(f * m for f, m in zip(counts, mids)) / sum(counts)


def check(counts=(30, 25, 20, 20, 5), first=1, width=5):
    k = len(counts) // 2
    base = first + k * width + Fraction(width - 1, 2)          # assumed mean: the middle class
    coded = sum(f * (i - k) for i, f in enumerate(counts))
    return base + width * Fraction(coded, sum(counts))
