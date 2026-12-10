"""ข้อ 29 — top view: back row all three cells, middle and front rows the outer two; front view heights 3, 2, 2 (left to right); right
view 2, 1, 3 (front to back). Each cell can stand min(front, right): 3 + 2 + 2, 1 + 1, 2 + 2 = 13.

The answer is the most cubes. ``solve`` adds the minima; ``check`` tries every height in every cell."""

PARAMS = {'top': ((1, 1, 1), (1, 0, 1), (1, 0, 1)), 'front': (3, 2, 2), 'right': (3, 1, 2)}
ANSWER = 13
VARIANTS = [{'front': (3, 3, 2)}, {'right': (3, 2, 2)}, {'top': ((1, 1, 1), (1, 1, 1), (1, 0, 1)), 'right': (3, 1, 2)}]
NOTE = "Rows are back, middle, front; the right view's left column is the front."


def solve(top=((1, 1, 1), (1, 0, 1), (1, 0, 1)), front=(3, 2, 2), right=(3, 1, 2)):
    return sum(min(front[c], right[r]) for r in range(3) for c in range(3) if top[r][c])


def check(top=((1, 1, 1), (1, 0, 1), (1, 0, 1)), front=(3, 2, 2), right=(3, 1, 2)):
    from itertools import product
    cells = [(r, c) for r in range(3) for c in range(3) if top[r][c]]
    best = None
    for hs in product(range(1, 4), repeat=len(cells)):
        h = dict(zip(cells, hs))
        if all(max([h[(r, c)] for r in range(3) if (r, c) in h] or [0]) == front[c] for c in range(3)) and \
           all(max([h[(r, c)] for c in range(3) if (r, c) in h] or [0]) == right[r] for r in range(3)):
            best = sum(hs) if best is None else max(best, sum(hs))
    return best
