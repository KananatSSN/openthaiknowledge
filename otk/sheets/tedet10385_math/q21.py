"""ข้อ 21 — Two cells complete the pairs; the other two are one of 6 free pairs.

``check`` tries every choice of the extra cells; e is the number 4."""
from itertools import combinations
from math import comb

PARAMS = {'e': 4}
ANSWER = 6
VARIANTS = [{'e': 2}]


def solve(e=4):
    return comb(6, (e - 2) // 2)


def check(e=4):
    rows = ('..###', '#....', '.....', '.#..#', '###.#')
    shaded = {(r, c) for r in range(5) for c in range(5) if rows[r][c] == '#'}
    free = [(r, c) for r in range(5) for c in range(5) if (r, c) not in shaded]
    n = 0
    for more in combinations(free, e):
        s = shaded | set(more)
        n += all((4 - r, 4 - c) in s for r, c in s)
    return n

