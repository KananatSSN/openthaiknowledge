"""ข้อ 5 — The first row still needs ♦ and ♥ in the last two cells.

``check`` fills the whole table in every way; e is a card given in the third cell of row 2 (none in the paper)."""
from itertools import permutations, product

PARAMS = {'e': ''}
ANSWER = 2
VARIANTS = [{'e': 'D'}]


def solve(e=''):
    column = {'S', 'C', 'D', 'H'} - {'S', 'D', 'H'}
    first = {'S', 'C', 'D', 'H'} - {'S'} - column
    return len(first - set(e))


def check(e=''):
    given = {(0, 0): 'S', (1, 0): 'C', (1, 1): 'S', (2, 1): 'D', (3, 1): 'H'}
    if e:
        given[1, 2] = e
    found = set()
    rows = list(permutations('SCDH'))
    for t in product(rows, repeat=4):
        if all(t[i][j] == v for (i, j), v in given.items()) and all(len(set(c)) == 4 for c in zip(*t)):
            found.add(t[0][2])
    return len(found)

