"""ข้อ 23 — The rings are at C, D, E, F and G.

``check`` fills the grid column by column; g is the grid with # for the diamond, r lists the numbers on the right and b the ones below."""
from itertools import combinations, product

PARAMS = {'g': ('A.###G', '....F#', '...E##', '..D.#.', '.C#.##', 'B....#'), 'r': (1, 1, 2, 2, 3, 4), 'b': (1, 2, 3, 4, 2, 1)}
ANSWER = 5
VARIANTS = [{'g': ('A.###G', '....F#', '...E##', '..D.#.', '.C#.##', 'B....#'), 'r': (1, 1, 2, 2, 3, 4), 'b': (2, 1, 3, 4, 2, 1)}]


def solve(g=('A.###G', '....F#', '...E##', '..D.#.', '.C#.##', 'B....#'), r=(1, 1, 2, 2, 3, 4), b=(1, 2, 3, 4, 2, 1)):
    choice = [[t for t in product((0, 1), repeat=6) if sum(t) == n and not any(x and c == '#' for x, c in zip(t, row))] for row, n in zip(g, r)]
    found = set()
    for rows in product(*choice):
        if all(sum(x) == n for x, n in zip(zip(*rows), b)):
            found.add(sum(x for t, row in zip(rows, g) for x, c in zip(t, row) if c.isalpha()))
    assert len(found) == 1
    return found.pop()


def check(g=('A.###G', '....F#', '...E##', '..D.#.', '.C#.##', 'B....#'), r=(1, 1, 2, 2, 3, 4), b=(1, 2, 3, 4, 2, 1)):
    ways = {(tuple(r), 0)}
    for c in range(6):
        free = [k for k in range(6) if g[k][c] != '#']
        new = set()
        for left, letters in ways:
            for pick in combinations(free, b[c]):
                rest = tuple(n - (k in pick) for k, n in enumerate(left))
                if min(rest) >= 0:
                    new.add((rest, letters + sum(g[k][c].isalpha() for k in pick)))
        ways = new
    found = {letters for left, letters in ways if not any(left)}
    return found.pop() if len(found) == 1 else None

