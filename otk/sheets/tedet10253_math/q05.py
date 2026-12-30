"""ข้อ 5 — 13 and 11.

``check`` counts the lines at every point; d is the number of diagonals in Helen's square."""
PARAMS = {'d': 1}
ANSWER = 24
VARIANTS = [{'d': 2}]


def solve(d=1):
    teddy = 6 + 1 + 3 + 3
    helen = 6 + 4 + d
    return teddy + helen


def check(d=1):
    # lines that end at each point, every line counted twice
    teddy = [2, 2, 3, 3, 3, 3, 3, 3, 2, 2]
    helen = [2] * 5 + [2 + 2] + [2] * 3
    assert (len(teddy), len(helen)) == (10, 9)
    return (sum(teddy) + sum(helen)) // 2 + d

