"""ชุดเสริม ข้อ 4 — with n marbles a box holds n/16 and a bag n/20: 3n/16 + 7n/20 = 43n/80 = 172, so n = 320 (option 1).

The answer is the marbles. ``check`` tries totals."""

from fractions import Fraction

PARAMS = {'boxes': 8, 'bags': 10, 'a': 3, 'b': 7, 'total': 172}
ANSWER = 320
VARIANTS = [{'total': 86}, {'a': 4, 'total': 192}, {'boxes': 4, 'total': 232}]


def solve(boxes=8, bags=10, a=3, b=7, total=172):
    v = total / (Fraction(a, 2 * boxes) + Fraction(b, 2 * bags))
    return int(v) if v.denominator == 1 else float(v)


def check(boxes=8, bags=10, a=3, b=7, total=172):
    for n in range(2, 10 ** 5, 2):
        box, bag = Fraction(n // 2, boxes), Fraction(n // 2, bags)
        if box.denominator == 1 and bag.denominator == 1 and a * box + b * bag == total:
            return n
    return None
