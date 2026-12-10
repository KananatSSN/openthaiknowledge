"""ข้อ 2.5 — the plot's area is 19 × 4 + 4 × 5 + 12 × 2 = 120 m²; the pond takes 3/10, 36 m², so 9 m long at 4 m wide.

The answer is the pond's length. ``pts`` are the plot's corners read from the figure. ``check`` counts unit squares."""

from fractions import Fraction

PARAMS = {'pts': ((0, 0), (19, 0), (19, 6), (7, 6), (7, 4), (4, 4), (4, 9), (0, 9)), 'share': (3, 10), 'w': 4}
ANSWER = 9
VARIANTS = [{'w': 3}, {'share': (1, 10)}, {'pts': ((0, 0), (20, 0), (20, 6), (0, 6))}]
NOTE = 'The plot is read from the figure as the transcript describes it.'


def solve(pts=((0, 0), (19, 0), (19, 6), (7, 6), (7, 4), (4, 4), (4, 9), (0, 9)), share=(3, 10), w=4):
    area = Fraction(abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))), 2)
    v = area * Fraction(*share) / w
    return int(v) if v.denominator == 1 else float(v)


def check(pts=((0, 0), (19, 0), (19, 6), (7, 6), (7, 4), (4, 4), (4, 9), (0, 9)), share=(3, 10), w=4):
    def inside(x, y):
        c = False
        for i in range(len(pts)):
            (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % len(pts)]
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                c = not c
        return c
    area = sum(1 for i in range(30) for j in range(30) if inside(i + 0.5, j + 0.5))
    v = Fraction(area * share[0], share[1] * w)
    return int(v) if v.denominator == 1 else float(v)
