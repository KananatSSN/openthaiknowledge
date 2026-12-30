"""ข้อ 26 — The shapes Z, +, W and I are never used. The answer is the option number.

``check`` fills the board cell by cell; o lists the options."""
from itertools import combinations

PARAMS = {'o': 'ZXFWI'}
ANSWER = 3
VARIANTS = [{'o': 'ZXWFI'}]


SHAPES = {'Z': ('##.', '.#.', '.##'), 'X': ('.#.', '###', '.#.'), 'F': ('.##', '##.', '.#.'), 'W': ('..#', '.##', '##.'), 'I': ('#####',), 'L': ('#...', '####'),
          'P': ('##', '##', '#.'), 'T': ('###', '.#.', '.#.'), 'U': ('#.#', '###'), 'V': ('..#', '..#', '###'), 'Y': ('.#..', '####'), 'N': ('##..', '.###')}


def turns(name):
    # all ways to turn the shape over and around, as sets of cells with the smallest cell first
    rows, out = SHAPES[name], set()
    for _ in range(2):
        for _ in range(4):
            rows = tuple(''.join(r[k] for r in reversed(rows)) for k in range(len(rows[0])))
            out.add(tuple((r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == '#'))
        rows = tuple(row[::-1] for row in rows)
    return out


def solve(o='ZXFWI'):
    board = {(r, c) for r in range(5) for c in range(3)}
    places = [(name, frozenset((r + i, c + j) for r, c in t)) for name in SHAPES for t in turns(name) for i in range(5) for j in range(3) if all((r + i, c + j) in board for r, c in t)]
    used = set()
    for a, b in combinations(places, 2):
        if a[0] != b[0] and not a[1] & b[1]:
            rest = board - a[1] - b[1]
            used |= {x for name, cells in places if cells == rest and name not in (a[0], b[0]) for x in (a[0], b[0], name)}
    hit = [k for k, s in enumerate(o, 1) if s in used]
    return hit[0] if len(hit) == 1 else None


def check(o='ZXFWI'):
    used = set()
    def fill(free, names):
        if not free:
            used.update(names)
            return
        r0, c0 = min(free)
        for name in set(SHAPES) - set(names):
            for t in turns(name):
                cells = {(r0 + r - t[0][0], c0 + c - t[0][1]) for r, c in t}
                if cells <= free:
                    fill(free - cells, names + [name])
    fill({(r, c) for r in range(5) for c in range(3)}, [])
    hit = [k for k, s in enumerate(o, 1) if s in used]
    return hit[0] if len(hit) == 1 else None

