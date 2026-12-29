"""ข้อ 28 — The squared deviations add to 2, 16, 2, 8 and 0.

``check`` compares the sums of squares of all differences between students."""
PARAMS = {'four': (14, 10, 12, 12)}
ANSWER = 2
VARIANTS = [{'four': (20, 4, 12, 12)}]


def solve(four=(14, 10, 12, 12)):
    rows = ((10, 11, 11, 12), (13, 13, 9, 9), (11, 12, 13, 12), four, (13, 13, 13, 13))
    s = [sum((x - sum(r) / 4) ** 2 for x in r) for r in rows]
    return s.index(max(s)) + 1


def check(four=(14, 10, 12, 12)):
    rows = ((10, 11, 11, 12), (13, 13, 9, 9), (11, 12, 13, 12), four, (13, 13, 13, 13))
    s = {i: sum((x - y) ** 2 for x in r for y in r) for i, r in enumerate(rows, 1)}
    return max(s, key=s.get)
