"""ข้อ 10 — In the fourth figure the square on top fixes one piece, and an S is left. The answer is the option number.

``check`` tries all ways to lay the pieces; o lists the rows of the figures."""
from itertools import combinations

PARAMS = {'o': (('####.', '.####'), ('.###', '.##.', '###.'), ('#...', '###.', '####'), ('...#', '####', '.###'), ('####', '####', '####', '####'))}
ANSWER = 4
VARIANTS = [{'o': (('####.', '.####'), ('...#', '####', '.###'), ('#...', '###.', '####'), ('.###', '.##.', '###.'), ('####', '####', '####', '####'))}]


def solve(o=(('####.', '.####'), ('.###', '.##.', '###.'), ('#...', '###.', '####'), ('...#', '####', '.###'), ('####', '####', '####', '####'))):
    SHAPES = [((0, 0), (0, 1), (0, 2), (1, 1)), ((0, 0), (1, -1), (1, 0), (1, 1)), ((0, 0), (1, 0), (2, 0), (1, 1)), ((0, 0), (1, -1), (1, 0), (2, 0))]
    def fill(free):
        if not free:
            return True
        r, c = min(free)
        return any(cells <= free and fill(free - cells) for cells in ({(r + a, c + b) for a, b in s} for s in SHAPES))
    bad = [k for k, f in enumerate(o, 1) if not fill({(r, c) for r, row in enumerate(f) for c, ch in enumerate(row) if ch == '#'})]
    return bad[0] if len(bad) == 1 else None


def check(o=(('####.', '.####'), ('.###', '.##.', '###.'), ('#...', '###.', '####'), ('...#', '####', '.###'), ('####', '####', '####', '####'))):
    bad = []
    for k, f in enumerate(o, 1):
        figure = frozenset((r, c) for r, row in enumerate(f) for c, ch in enumerate(row) if ch == '#')
        # a piece is a middle square with three of its four neighbours
        pieces = [frozenset({(r, c), *three}) for r, c in figure for three in combinations([(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)], 3)]
        reached = {frozenset()}
        for _ in range(len(figure) // 4):
            reached = {done | p for done in reached for p in pieces if p <= figure and not p & done}
        if figure not in reached:
            bad.append(k)
    return bad[0] if len(bad) == 1 else None

