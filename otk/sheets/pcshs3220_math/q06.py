"""ข้อ 6 — columns of 3, 4, 3, 2 unit squares hold 12 unit squares, 5 of side 2 and 1 of side 3: 18.

The answer is the number of squares. ``solve`` counts by width windows; ``check`` tests every square cell by cell."""

PARAMS = {'h': (3, 4, 3, 2)}
ANSWER = 18
VARIANTS = [{'h': (4, 4, 4, 4)}, {'h': (1, 2, 3, 4)}, {'h': (2, 5, 5, 3, 1)}]


def solve(h=(3, 4, 3, 2)):
    n = 0
    for k in range(1, max(h) + 1):
        for i in range(len(h) - k + 1):
            n += max(0, min(h[i:i + k]) - k + 1)
    return n


def check(h=(3, 4, 3, 2)):
    cells = {(x, y) for x, hh in enumerate(h) for y in range(hh)}
    n = 0
    for k in range(1, 20):
        for x in range(len(h)):
            for y in range(max(h)):
                n += all((x + i, y + j) in cells for i in range(k) for j in range(k))
    return n
