"""ข้อ 25 — Three choices for each of three rooms.

``check`` counts room by room with the last number; r is the number of rooms."""
PARAMS = {'r': 7}
ANSWER = 27
VARIANTS = [{'r': 6}]


def solve(r=7):
    return 3 ** (r - 4)


def check(r=7):
    ways = {k: int(k == 4) for k in (1, 2, 3, 4)}
    for _ in range(4, r):
        ways = {k: sum(n for j, n in ways.items() if j != k) for k in ways}
    return sum(ways.values())

