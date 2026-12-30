"""ข้อ 24 — 3 lies under 1, 1 under 4, 4 under 2 and 2 under 5. The answer is the number of the sheet.

``check`` takes the sheets off from the top; g is the picture."""
from itertools import permutations, product

PARAMS = {'g': ('33AA', '1BAA', '4BB5', '4255')}
ANSWER = 3
VARIANTS = [{'g': ('55AA', '1BAA', '4BB3', '4233')}]


def solve(g=('33AA', '1BAA', '4BB5', '4255')):
    names = sorted(set(''.join(g)))
    spots = {}
    for x in names:
        seen = {(r, c) for r in range(4) for c in range(4) if g[r][c] == x}
        spots[x] = [s for a, b in product(range(3), repeat=2) for s in [{(a, b), (a + 1, b), (a, b + 1), (a + 1, b + 1)}] if seen <= s]
    last = set()
    for choice in product(*(spots[x] for x in names)):
        sheets = dict(zip(names, choice))
        # x lies on every sheet that has a place where x is seen
        under = {(g[r][c], x) for x, s in sheets.items() for r, c in s if g[r][c] != x}
        for order in permutations([x for x in names if x not in 'AB']):
            full = ('A', 'B', *order)
            if all(full.index(a) < full.index(b) for a, b in under):
                last.add(order[-1])
    assert len(last) == 1
    return int(last.pop())


def check(g=('33AA', '1BAA', '4BB5', '4255')):
    left = [list(r) for r in g]
    names = set(''.join(g))
    while True:
        free = []
        for a, b in product(range(3), repeat=2):
            spot = [(a, b), (a + 1, b), (a, b + 1), (a + 1, b + 1)]
            kinds = {left[r][c] for r, c in spot} - {'?'}
            if len(kinds) == 1:
                x = kinds.pop()
                if sum(row.count(x) for row in left) == sum(left[r][c] == x for r, c in spot):
                    free.append((x, spot))
        x, spot = min(free)
        if len(names) == 1:
            return int(x)
        # a sheet that must go before the last one
        names.discard(x)
        for r, c in spot:
            left[r][c] = '?'

