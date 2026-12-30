"""ข้อ 22 — One with 0.75 × 8, three with 1 × 6, one with 1.5 × 4 and three with 2 × 3.

``check`` counts the ways that look the same after a flip; n is the number of parts."""
from fractions import Fraction
from itertools import product

PARAMS = {'n': 8}
ANSWER = 8
VARIANTS = [{'n': 4}]


def solve(n=8):
    # lengths in quarters of a centimetre
    wide, high = 32, 24
    size = wide * high // n
    kinds = set()
    for a in range(1, high + 1):
        if size % a or a * a > size:
            continue
        b = size // a
        todo = [()]
        while todo:
            t = todo.pop()
            if len(t) == n:
                views = []
                for fx, fy in product((False, True), repeat=2):
                    views.append(tuple(sorted((wide - x - w if fx else x, high - y - h if fy else y, w, h) for x, y, w, h in t)))
                kinds.add(min(views))
                continue
            # the highest free place, then the one on the left
            ys = {0} | {y + h for x, y, w, h in t}
            xs = {0} | {x + w for x, y, w, h in t}
            y0, x0 = min((v, u) for u in xs for v in ys if u < wide and v < high and not any(x <= u < x + w and y <= v < y + h for x, y, w, h in t))
            for w, h in {(a, b), (b, a)}:
                if x0 + w <= wide and y0 + h <= high and not any(x0 < x + p and x < x0 + w and y0 < y + r and y < y0 + h for x, y, p, r in t):
                    todo.append((*t, (x0, y0, w, h)))
    return len(kinds)


def check(n=8):
    # Burnside: ways that stay the same under each of the four moves, on a grid of cells
    wide, high = 32, 24
    size = wide * high // n
    total = 0
    for a in range(1, high + 1):
        if size % a or a * a > size:
            continue
        b = size // a
        ways = []

        def fill(level, t, wide=wide, high=high, sizes=((a, b), (b, a)), ways=ways):
            low = min(level)
            if low == high:
                ways.append(frozenset(t))
                return
            x = level.index(low)
            for w, h in set(sizes):
                if x + w <= wide and low + h <= high and all(v == low for v in level[x:x + w]):
                    fill(level[:x] + [low + h] * w + level[x + w:], [*t, (x, low, w, h)])

        fill([0] * wide, [])
        for fx, fy in product((False, True), repeat=2):
            total += sum(frozenset((wide - x - w if fx else x, high - y - h if fy else y, w, h) for x, y, w, h in t) == t for t in ways)
    return Fraction(total, 4)

