"""ข้อ 2 — The strip has nine cells.

``check`` measures the strip from end to end; n is the number of cells."""
PARAMS = {'n': 9}
ANSWER = 9
VARIANTS = [{'n': 7}]


def solve(n=9):
    return n


def check(n=9):
    ends = [0]
    for _ in range(n):
        ends.append(ends[-1] + 1)
    return ends[-1] - ends[0]

