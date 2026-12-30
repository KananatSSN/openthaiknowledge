"""ข้อ 5 — Six at the dark corners and two between them.

``check`` finds the pattern row by row; r lists the kinds of the rows."""
PARAMS = {'r': 'PQQQPPPQQQP'}
ANSWER = 8
VARIANTS = [{'r': 'PQQQPQQQP'}]


def solve(r='PQQQPPPQQQP'):
    rows = [{'P': 'X..XX..XX..X', 'Q': '.XX..XX..XX.'}[k] for k in r]
    small = ('X..X', '.XX.', '.XX.', '.XX.', 'X..X')
    return sum(all(rows[y + i][x:x + 4] == t for i, t in enumerate(small)) for y in range(len(rows) - 4) for x in range(9))


def check(r='PQQQPPPQQQP'):
    # rows P match at 0, 4 and 8, rows Q at 2 and 6, with the other row in between
    count = 0
    for y in range(len(r) - 4):
        count += {'PQQQP': 3, 'QPPPQ': 2}.get(r[y:y + 5], 0)
    return count

