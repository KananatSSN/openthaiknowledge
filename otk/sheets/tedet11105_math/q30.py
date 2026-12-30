"""ข้อ 30 — The school is at (7, 3).

``check`` tries every crossing; h lists the houses."""
PARAMS = {'h': [(1, 0), (3, 3), (7, 8), (10, 1), (11, 6)]}
ANSWER = 30
VARIANTS = [{'h': [(1, 0), (3, 3), (7, 8), (10, 1), (11, 8)]}]


def solve(h=[(1, 0), (3, 3), (7, 8), (10, 1), (11, 6)]):
    x = sorted(a for a, _ in h)[len(h) // 2]
    y = sorted(b for _, b in h)[len(h) // 2]
    return sum(abs(a - x) + abs(b - y) for a, b in h)


def check(h=[(1, 0), (3, 3), (7, 8), (10, 1), (11, 6)]):
    return min(sum(abs(a - x) + abs(b - y) for a, b in h) for x in range(12) for y in range(9))
