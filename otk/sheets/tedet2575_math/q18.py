"""ข้อ 18 — Two rows of three; with each, four free pairs or two pairs in the other row of three.

``check`` tests all choices of seats; f lists the free seats."""
PARAMS = {'f': (('C', (2, 3, 6, 7)), ('B', (3, 4, 5, 9, 10)), ('A', (2, 3, 5, 7, 8, 9)))}
ANSWER = 12
VARIANTS = [{'f': (('C', (2, 3, 6, 7)), ('B', (3, 4, 5, 9, 10)), ('A', (2, 3, 5, 7, 8)))}]


def solve(f=(('C', (2, 3, 6, 7)), ('B', (3, 4, 5, 9, 10)), ('A', (2, 3, 5, 7, 8, 9)))):
    blocks = []
    for row, seats in f:
        for s in seats:
            if blocks and blocks[-1][0] == row and blocks[-1][2] == s - 1 and s != 6:
                blocks[-1][2] = s
            else:
                blocks.append([row, s, s])
    size = [b[2] - b[1] + 1 for b in blocks]
    return sum((x - 2) * (y - 1) for i, x in enumerate(size) if x >= 3 for j, y in enumerate(size) if i != j and y >= 2)


def check(f=(('C', (2, 3, 6, 7)), ('B', (3, 4, 5, 9, 10)), ('A', (2, 3, 5, 7, 8, 9)))):
    free = {(row, s) for row, seats in f for s in seats}

    def runs(k):
        return [frozenset((row, s + i) for i in range(k)) for row, seats in f for s in seats if (s <= 5) == (s + k - 1 <= 5) and all((row, s + i) in free for i in range(k))]
    return len({(a, b) for a in runs(2) for b in runs(3) if not a & b})

