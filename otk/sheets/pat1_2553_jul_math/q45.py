"""ข้อ 45 — the figure is a triangle of dots in rows of 1, 2, 3 and 4. The equilateral triangles include the tilted ones; four dots have to go.

``rows`` is the number of rows. ``solve`` breaks one triangle at a time; ``check`` tries all sets of dots."""
from itertools import combinations

PARAMS = {'rows': 4}
ANSWER = 4
VARIANTS = [{'rows': 2}, {'rows': 3}, {'rows': 1}]


def triangles(rows):
    # (a, b) steps along two sides that meet at 60°; the squared length of (p, q) is p² + pq + q²
    dots = [(a, b) for a in range(rows) for b in range(rows - a)]
    size = lambda P, Q: (P[0] - Q[0]) ** 2 + (P[0] - Q[0]) * (P[1] - Q[1]) + (P[1] - Q[1]) ** 2
    return dots, [t for t in combinations(dots, 3) if size(t[0], t[1]) == size(t[1], t[2]) == size(t[0], t[2])]


def solve(rows):
    _, found = triangles(rows)

    def need(left, most):
        if not left:
            return 0
        if most == 0:
            return 99
        best = 99
        for dot in left[0]:                               # one of its corners has to go
            best = min(best, 1 + need([t for t in left if dot not in t], min(most, best) - 1))
        return best
    return need(found, 10)


def check(rows):
    dots, found = triangles(rows)
    masks = [sum(1 << dots.index(d) for d in t) for t in found]
    keep = max(bin(m).count('1') for m in range(1 << len(dots)) if all(m & t != t for t in masks))
    return len(dots) - keep
