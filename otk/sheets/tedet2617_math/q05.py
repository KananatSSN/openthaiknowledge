"""ข้อ 5 — 24 is a multiple of the period 6. The answer is the option number.

``check`` writes the row down (c, s, t for the shapes, 0 white, 1 striped); n is the place 24."""
PARAMS = {'n': 24, 'o': ('s0', 't0', 'c1', 's1', 't1')}
ANSWER = 5
VARIANTS = [{'n': 22, 'o': ('s0', 't0', 'c1', 's1', 't1')}]


def solve(n=24, o=('s0', 't0', 'c1', 's1', 't1')):
    return o.index('cst'[(n - 1) % 3] + str((n - 1) % 2)) + 1


def check(n=24, o=('s0', 't0', 'c1', 's1', 't1')):
    row = ['c0', 's1', 't0', 'c1', 's0', 't1']
    while len(row) < n:
        row.append(row[-6])
    return o.index(row[n - 1]) + 1

