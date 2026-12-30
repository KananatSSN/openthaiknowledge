"""ข้อ 7 — The solid is a prism on a T of four squares.

``check`` finds the height from the 18 squares of the net and the outline of the T; h is the height 1."""
PARAMS = {'h': 1}
ANSWER = 4
VARIANTS = [{'h': 2}]


def solve(h=1):
    return 4 * h


def check(h=1):
    T = {(0, 0), (1, 0), (2, 0), (1, 1)}
    outer = sum((x + dx, y + dy) not in T for x, y in T for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    net = 8 + outer * h
    assert h != 1 or net == 1 + 3 + 1 + 7 + 1 + 3 + 2
    return len(T) * (net - 2 * len(T)) // outer

