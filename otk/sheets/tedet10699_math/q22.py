"""ข้อ 22 — Six corners lose r² − 3r²/4 each.

``check`` finds the corners of the free floor on a grid; r is the radius 16."""
from fractions import Fraction

PARAMS = {'r': 16}
ANSWER = 384
VARIANTS = [{'r': 12}]


def solve(r=16):
    corners = 4 - 2 + 2 + 2                      # the bed and the wardrobe each replace one corner by two
    return corners * (r * r - Fraction(3 * r * r, 4))


def check(r=16):
    rows = ['.....###', '........', '........', '##......', '##..##..', '##......']
    free = {(i, j) for i, row in enumerate(rows) for j, ch in enumerate(row) if ch == '.'}
    n = 0
    for i, j in free:
        for a in (1, -1):
            for b in (1, -1):
                n += (i + a, j) not in free and (i, j + b) not in free
    return n * (4 * r * r - 3 * r * r) / Fraction(4)

