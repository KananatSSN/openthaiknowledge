"""ข้อ 22 — 410 + 115 + 272 + 51.

``check`` adds large and small pictures; p lists the points."""
PARAMS = {'p': (10, 5, 8, 3)}
ANSWER = 848
VARIANTS = [{'p': (10, 6, 8, 3)}]


def solve(p=(10, 5, 8, 3)):
    return sum(a * b for a, b in zip((41, 23, 34, 17), p))


def check(p=(10, 5, 8, 3)):
    total = 0
    for large, small, x in zip((4, 2, 3, 1), (1, 3, 4, 7), p):
        total += large * 10 * x + small * x
    return total

