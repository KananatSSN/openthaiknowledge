"""ข้อ 19 — Two in each square and one across each inner line.

``check`` draws the lines and tries all triples of points; n is the number of the figure."""
from itertools import combinations

PARAMS = {'n': 8}
ANSWER = 23
VARIANTS = [{'n': 9}]


def solve(n=8):
    return 2 * n + n - 1


def check(n=8):
    lines = [{(x, 0) for x in range(n + 1)}, {(x, 1) for x in range(n + 1)}]
    lines += [{(x, 0), (x, 1)} for x in range(n + 1)]
    lines += [{(x, x % 2), (x + 1, 1 - x % 2)} for x in range(n)]
    pts = [(x, y) for x in range(n + 1) for y in (0, 1)]
    def joined(p, r):
        return any(p in s and r in s for s in lines)
    return sum(joined(p, r) and joined(p, s) and joined(r, s) and not any({p, r, s} <= t for t in lines) for p, r, s in combinations(pts, 3))

