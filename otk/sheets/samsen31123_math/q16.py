"""ข้อ 16 — the staircase's column heights are 5, 5, 4, 4, 3, 3, 1, 1; counting squares of every size gives 47.

The answer is the number of squares. The shape is read from the picture. ``solve`` counts by windows of columns; ``check`` tests every
square cell by cell."""

PARAMS = {'h': (5, 5, 4, 4, 3, 3, 1, 1)}
ANSWER = 47
VARIANTS = [{'h': (3, 3, 2, 2)}, {'h': (5, 5, 5, 5, 5)}, {'h': (4, 4, 4, 2, 2, 1)}]
NOTE = 'The staircase is read from the picture as the transcript describes it.'


def solve(h=(5, 5, 4, 4, 3, 3, 1, 1)):
    n = 0
    for k in range(1, max(h) + 1):
        for i in range(len(h) - k + 1):
            n += max(0, min(h[i:i + k]) - k + 1)
    return n


def check(h=(5, 5, 4, 4, 3, 3, 1, 1)):
    cells = {(x, y) for x, hh in enumerate(h) for y in range(hh)}
    return sum(1 for k in range(1, 10) for x in range(len(h)) for y in range(max(h))
               if all((x + i, y + j) in cells for i in range(k) for j in range(k)))
