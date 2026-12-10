"""ข้อ 30 — a tile may not touch the diagonal even at a corner, so in the upper part every cell has column ≥ row + 2; each side has 12
placements, and 86 of the 144 pairs share no row and no column: 86/144 = 43/72, so 100a + b = 4372.

The answer is 100a + b for an n × n grid. ``solve`` lists placements as cell sets; ``check`` uses interval overlaps of the tiles'
spans."""

from fractions import Fraction

PARAMS = {'n': 8}
ANSWER = 4372
VARIANTS = [{'n': 9}, {'n': 10}, {'n': 7}]


def solve(n=8):
    up, lo = [], []
    for r in range(n):
        for c in range(n):
            for cells in ([(r, c + i) for i in range(4)], [(r + i, c) for i in range(4)]):
                if any(x >= n or y >= n for x, y in cells):
                    continue
                if all(y >= x + 2 for x, y in cells):
                    up.append(cells)
                if all(x >= y + 2 for x, y in cells):
                    lo.append(cells)
    good = sum(1 for p in up for q in lo if not ({x for x, _ in p} & {x for x, _ in q}) and not ({y for _, y in p} & {y for _, y in q}))
    v = Fraction(good, len(up) * len(lo))
    return 100 * v.numerator + v.denominator


def check(n=8):
    def spans(side):
        out = []
        for x0 in range(n + 1):
            for y0 in range(n + 1):
                for w, h in ((4, 1), (1, 4)):
                    x1, y1 = x0 + w, y0 + h              # x = column, y = row (down)
                    if x1 > n or y1 > n:
                        continue
                    # the closed rectangle must miss the line y = x
                    if side == "up" and x0 > y1:
                        out.append(((x0, x1), (y0, y1)))
                    if side == "lo" and y0 > x1:
                        out.append(((x0, x1), (y0, y1)))
        return out
    overlap = lambda a, b: a[0] < b[1] and b[0] < a[1]
    U, L = spans("up"), spans("lo")
    good = sum(1 for p in U for q in L if not overlap(p[0], q[0]) and not overlap(p[1], q[1]))
    v = Fraction(good, len(U) * len(L))
    return 100 * v.numerator + v.denominator
