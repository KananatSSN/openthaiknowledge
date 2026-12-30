"""ข้อ 28 — Pairs of lines from the top with the base or the slanted line, and the triangles in the left corner.

``check`` crosses the lines in coordinates; n is the 3 inner lines."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'n': 3}
ANSWER = 24
VARIANTS = [{'n': 2}]


def solve(n=3):
    lines = n + 2
    return 2 * (lines * (lines - 1) // 2) + (lines - 1)


def check(n=3):
    top = (Fraction(5), Fraction(12))
    feet = [(Fraction(12 * k, n + 1), Fraction(0)) for k in range(n + 2)]
    right = feet[-1]
    end = ((top[0] + right[0]) / 2, (top[1] + right[1]) / 2)
    seg = [(top, f) for f in feet] + [(feet[0], right), (feet[0], end)]
    def meet(s, t):
        (ax, ay), (bx, by) = s
        (cx, cy), (dx, dy) = t
        den = (bx - ax) * (dy - cy) - (by - ay) * (dx - cx)
        u = ((cx - ax) * (dy - cy) - (cy - ay) * (dx - cx)) / den
        w = ((cx - ax) * (by - ay) - (cy - ay) * (bx - ax)) / den
        return (ax + u * (bx - ax), ay + u * (by - ay)) if 0 <= u <= 1 and 0 <= w <= 1 else None
    count = 0
    for a, b, c in combinations(seg, 3):
        p = [meet(a, b), meet(b, c), meet(a, c)]
        count += None not in p and len(set(p)) == 3
    return count

