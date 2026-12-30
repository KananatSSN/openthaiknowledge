"""ข้อ 19 — 8 + 8 + 8 + 7 + 7 marbles need not contain nine of a colour.

``check`` looks for the largest bad draw; c lists the numbers of the colours."""
PARAMS = {'c': (10, 9, 8, 7, 7)}
ANSWER = 39
VARIANTS = [{'c': (10, 9, 8, 7, 5)}]


def solve(c=(10, 9, 8, 7, 7)):
    return sum(min(x, 8) for x in c) + 1


def check(c=(10, 9, 8, 7, 7)):
    bad = {0}
    for x in c:
        bad = {s + k for s in bad for k in range(min(x, 8) + 1)}
    return max(bad) + 1

