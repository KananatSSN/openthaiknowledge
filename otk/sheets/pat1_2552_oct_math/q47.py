"""ข้อ 47 — (24 + x + y)/6 = (x + y)/2 gives x + y = 12 and the mean 6. The distances add to 14 + (y − x) = 16: 2.

8/3 is ``md``. ``check`` tries x and y in halves."""
from fractions import Fraction

PARAMS = {'md': Fraction(8, 3)}
ANSWER = 2
VARIANTS = [{'md': Fraction(5, 2)}, {'md': 3}, {'md': Fraction(17, 6)}]


def solve(md):
    return 6 * md - 14


def check(md):
    H = [Fraction(k, 2) for k in range(8, 19)]
    out = []
    for x in H:
        for y in H:
            data = (1, 4, x, y, 9, 10)
            m = sum(data) / 6
            if x <= y and m == (x + y) / 2 and sum(abs(v - m) for v in data) == 6 * md:
                out.append(y - x)
    return out[0] if len(out) == 1 else None
