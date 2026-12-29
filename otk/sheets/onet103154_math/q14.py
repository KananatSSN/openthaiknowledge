"""ข้อ 14 — x = 3 goes with both 3 and −1, so r is not a function because of (3, 3) and (3, −1).

The answer gives the clashing points in order of y, or 'เป็นฟังก์ชัน'. ``check`` compares every pair of points."""
from itertools import combinations

POINTS = ((-1, 1), (1, 1), (2, 2), (3, 3), (3, -1))
PARAMS = {'points': POINTS}
ANSWER = '(3, -1), (3, 3)'
VARIANTS = [{'points': POINTS[:4]}, {'points': (*POINTS[:4], (1, -2))}]


def solve(points=POINTS):
    seen = {}
    for x, y in points:
        seen.setdefault(x, []).append(y)
    bad = [(x, y) for x, ys in sorted(seen.items()) if len(ys) > 1 for y in sorted(ys)]
    return ', '.join(f'({x}, {y})' for x, y in bad) or 'เป็นฟังก์ชัน'


def check(points=POINTS):
    bad = set()
    for p, q in combinations(points, 2):
        if p[0] == q[0] and p[1] != q[1]:
            bad |= {p, q}
    return ', '.join(f'({x}, {y})' for x, y in sorted(bad)) or 'เป็นฟังก์ชัน'
