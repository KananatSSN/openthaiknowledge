"""ข้อ 11 — The strip runs through 10 squares; a fold uses a whole square.

``check`` follows the strip; d is the 3 steps down."""
PARAMS = {'d': 3}
ANSWER = 10
VARIANTS = [{'d': 5}]


def solve(d=3):
    # steps right, down, right and up, and the first square
    return 1 + 1 + d + 2 + d


def check(d=3):
    at, cells = (0, 0), [(0, 0)]
    for dx, dy, n in ((1, 0, 1), (0, 1, d), (1, 0, 2), (0, -1, d)):
        for _ in range(n):
            at = (at[0] + dx, at[1] + dy)
            cells.append(at)
    return len(set(cells))

