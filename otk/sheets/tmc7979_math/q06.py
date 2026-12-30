"""ข้อ 6 — The sides are 2, 2, 1, so the height on the side 1 is √15/2 and the area √15/4.

``check`` uses Heron's formula; around is the perimeter and the answer is 16 times the square of the area."""
from fractions import Fraction

PARAMS = {'around': 5}
ANSWER = (15,)
VARIANTS = [{'around': 7}]


def solve(around=5):
    out = set()
    for a in range(1, around):
        b = around - 2 * a
        if 0 < b < 2 * a:
            out.add(16 * (a * a - Fraction(b * b, 4)) * b * b / 4)
    return tuple(sorted(out))


def check(around=5):
    out = set()
    for a in range(1, around):
        for b in range(a, around):
            c = around - a - b
            if c >= b and a + b > c and (a == b or b == c):
                out.add(around * (around - 2 * a) * (around - 2 * b) * (around - 2 * c))
    return tuple(sorted(out))

