"""ข้อ 18 — The horse has 19 squares and the pieces 23, so the piece of four is left. The answer is the option number.

``check`` lays the pieces on the horse; o lists the pieces in the order of the options."""
PARAMS = {'o': (0, 1, 2, 3, 4)}
ANSWER = 2
VARIANTS = [{'o': (0, 2, 3, 1, 4)}]


PIECES = (('##', '#.'), ('##.', '.##'), ('###', '##.'), ('#...', '####', '.#..'), ('#####',))
HORSE = ('##.....', '.#.....', '.#.....', '.######', '.#####.', '.#...#.', '.#...#.')


def cells(rows):
    return frozenset((r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == '#')


def turns(rows):
    out = set()
    for _ in range(2):
        for _ in range(4):
            rows = tuple(''.join(r[k] for r in reversed(rows)) for k in range(len(rows[0])))
            out.add(cells(rows))
        rows = tuple(row[::-1] for row in rows)
    return out


def solve(o=(0, 1, 2, 3, 4)):
    size = [len(cells(PIECES[k])) for k in o]
    return size.index(sum(size) - len(cells(HORSE))) + 1


def check(o=(0, 1, 2, 3, 4)):
    horse = cells(HORSE)
    def fill(free, left):
        if not free:
            return [left]
        r, c = min(free)
        found = []
        for k in left:
            for t in turns(PIECES[k]):
                a, b = min(t)
                piece = {(r + x - a, c + y - b) for x, y in t}
                if piece <= free:
                    found += fill(free - piece, left - {k})
        return found
    unused = set().union(*fill(horse, frozenset(range(5))))
    return o.index(unused.pop()) + 1 if len(unused) == 1 else None

