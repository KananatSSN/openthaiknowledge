"""ข้อ 12 — 7 squares in one quarter.

``check`` follows the lines in small steps; p lists the corners of the lines, the last one is the start of the arc."""
from fractions import Fraction

PARAMS = {'p': ((2, 0), (0, 1), (3, 3))}
ANSWER = 28
VARIANTS = [{'p': ((2, 0), (0, 2), (3, 3))}]


def solve(p=((2, 0), (0, 1), (3, 3))):
    cells = {(3, 2)}                          # the quarter circle stays in one square
    for (a, b), (c, d) in zip(p, p[1:]):
        marks = {Fraction(0), Fraction(1)}
        marks |= {Fraction(v - s, e - s) for s, e in ((a, c), (b, d)) if s != e for v in range(min(s, e), max(s, e) + 1)}
        marks = sorted(marks)
        for s, e in zip(marks, marks[1:]):
            m = (s + e) / 2
            cells.add((int(a + m * (c - a)), int(b + m * (d - b))))
    return 4 * len(cells)


def check(p=((2, 0), (0, 1), (3, 3))):
    def crosses(x, y):
        for (a, b), (c, d) in zip(p, p[1:]):
            sides = [(c - a) * (v - b) - (d - b) * (u - a) for u in (x, x + 1) for v in (y, y + 1)]
            if min(sides) < 0 < max(sides) and min(a, c) <= x < max(a, c) and min(b, d) <= y < max(b, d):
                return True
        return (x, y) == (3, 2)
    quarter = {(x, y) for x in range(5) for y in range(3) if crosses(x, y)}
    return len({(u, v) for x, y in quarter for u in (x, 9 - x) for v in (y, -1 - y)})

