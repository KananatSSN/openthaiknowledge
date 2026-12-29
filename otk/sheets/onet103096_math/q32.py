"""ข้อ 32 — Step n is an (n + 1) × (n + 1) square with n + 1 shaded cells: 100² − 100 = 9,900 white ones.

``check`` goes through the cells."""

PARAMS = {'step': 99}
ANSWER = 9900
VARIANTS = [{'step': 3}, {'step': 20}, {'step': 49}]


def solve(step=99):
    return step * (step + 1)


def check(step=99):
    side = step + 1
    return sum(r != c for r in range(side) for c in range(side))
