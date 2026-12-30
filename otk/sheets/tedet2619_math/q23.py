"""ข้อ 23 — Tile A is on the slanted line of the first tile. The answer is the option number.

``check`` lays the tiles one by one; o lists the place of the white square in the options."""
PARAMS = {'o': ('UL', 'LL', 'LR', 'UR', 'UR+LL')}
ANSWER = 1
VARIANTS = [{'o': ('LR', 'LL', 'UL', 'UR', 'UR+LL')}]


def solve(o=('UL', 'LL', 'LR', 'UR', 'UR+LL')):
    return o.index('UL' if (4 + 4) % 2 == 0 else 'LR') + 1


def check(o=('UL', 'LL', 'LR', 'UR', 'UR+LL')):
    other = {'UL': 'LR', 'LR': 'UL'}
    tile = {(0, 0): 'UL'}
    for r in range(5):
        for c in range(5):
            if (r, c) not in tile:
                tile[r, c] = other[tile[r, c - 1] if c else tile[r - 1, c]]
    return o.index(tile[4, 4]) + 1

