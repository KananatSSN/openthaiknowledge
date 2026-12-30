"""ข้อ 23 — 6, 7 and 8 may stay.

``check`` searches all moves step by step; c lists the cards."""
PARAMS = {'c': (4, 6, 1, 5, 3, 7, 2, 8)}
ANSWER = 5
VARIANTS = [{'c': (3, 1, 4, 2, 5)}]


def solve(c=(4, 6, 1, 5, 3, 7, 2, 8)):
    best = 0
    for a in c:
        k, at = a, c.index(a)
        while k + 1 in c and c.index(k + 1) > at:
            k, at = k + 1, c.index(k + 1)
        best = max(best, k - a + 1)
    return len(c) - best


def check(c=(4, 6, 1, 5, 3, 7, 2, 8)):
    goal = tuple(sorted(c))
    level, seen, n = {c}, {c}, 0
    while goal not in level:
        new = set()
        for row in level:
            for i in range(1, len(row) - 1):
                rest = row[:i] + row[i + 1:]
                new |= {(row[i],) + rest, rest + (row[i],)}
        level = new - seen
        seen |= level
        n += 1
    return n

