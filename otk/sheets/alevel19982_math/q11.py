"""ข้อ 11 — A staircase of n steps takes n² + 3n matches; n = 30 uses all 990.

The figure shows 4, 10 and 18 matches. ``check`` counts the edges of the squares."""
import math

PARAMS = {'matches': 990}
ANSWER = 30
VARIANTS = [{'matches': 500}, {'matches': 1100}, {'matches': 200}]


def solve(matches=990):
    return (math.isqrt(9 + 4 * matches) - 3) // 2


def check(matches=990):
    edges, n = set(), 0
    while True:
        for x in range(n + 1):                   # one more square on each column
            y = n - x
            edges |= {(x, y, 'h'), (x, y + 1, 'h'), (x, y, 'v'), (x + 1, y, 'v')}
        if len(edges) > matches:
            return n
        n += 1
