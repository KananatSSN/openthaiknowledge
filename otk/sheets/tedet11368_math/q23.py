"""ข้อ 23 — Four ways.

``check`` turns every part by a half turn; f is the figure."""
from itertools import combinations

PARAMS = {'f': ('#...', '####', '####', '...#')}
ANSWER = 4
VARIANTS = [{'f': ('#..', '###', '###', '..#')}]


def solve(f=('#...', '####', '####', '...#')):
    cells = [(r, c) for r, t in enumerate(f) for c, x in enumerate(t) if x == '#']


    def joined(s):
        seen, todo = set(), [min(s)]
        while todo:
            r, c = todo.pop()
            if (r, c) in s and (r, c) not in seen:
                seen.add((r, c))
                todo += [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]
        return seen == s


    def views(s):
        out = set()
        for m in (1, -1):
            t = [(r, m * c) for r, c in s]
            for _ in range(4):
                t = [(c, -r) for r, c in t]
                a, b = min(r for r, _ in t), min(c for _, c in t)
                out.add(frozenset((r - a, c - b) for r, c in t))
        return out


    count = 0
    for t in combinations(cells[1:], len(cells) // 2 - 1):
        one = {cells[0], *t}
        two = set(cells) - one
        count += joined(one) and joined(two) and bool(views(one) & views(two))
    return count


def check(f=('#...', '####', '####', '...#')):
    # grow the part with the first box; the half turn of the figure gives the other part
    cells = {(r, c) for r, t in enumerate(f) for c, x in enumerate(t) if x == '#'}
    high, wide = len(f) - 1, len(f[0]) - 1
    parts = {frozenset({(0, 0)})}
    for _ in range(len(cells) // 2 - 1):
        parts = {s | {n} for s in parts for r, c in s for n in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)) if n in cells - s}
    return sum({(high - r, wide - c) for r, c in s} == cells - s for s in parts)

