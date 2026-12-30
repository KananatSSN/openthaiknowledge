"""ข้อ 17 — 15 places are filled.

``check`` writes the rows as one long band and moves down; n is the number of the picture."""
PARAMS = {'n': 4}
ANSWER = 10
VARIANTS = [{'n': 3}]


def solve(n=4):
    row = lambda k: min(2 * k + 1, 5)          # k rows away from the change of colour
    white = 5 - n
    return 25 - sum(row(k) for k in range(white)) - sum(row(k) for k in range(n))


def check(n=4):
    band = [5, 5, 5, 3, 1, 1, 3, 5, 5, 5]
    seen = [band[5 - (5 - k):][:5] for k in range(1, 5)]
    assert seen[0] == [5, 5, 3, 1, 1] and seen[1] == [5, 3, 1, 1, 3] and seen[2] == [3, 1, 1, 3, 5]
    return sum(5 - v for v in seen[n - 1])

