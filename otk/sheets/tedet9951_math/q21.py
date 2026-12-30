"""ข้อ 21 — 8 and nine times 7.

``check`` counts the sides one by one; n is the number of octagons."""
PARAMS = {'n': 10}
ANSWER = 71
VARIANTS = [{'n': 12}]


def solve(n=10):
    return 7 * n + 1


def check(n=10):
    matches = set()
    for k in range(n):
        matches |= {(k, side) for side in range(1, 7)} | {('between', k), ('between', k + 1)}
    return len(matches)

