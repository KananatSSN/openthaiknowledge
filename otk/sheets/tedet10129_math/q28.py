"""ข้อ 28 — Two days with alfalfa alone, three mixed and two with cabbage alone.

``check`` goes through the weeks day by day; a is the number of plants eaten."""
PARAMS = {'a': 30}
ANSWER = 7
VARIANTS = [{'a': 39}]


def solve(a=30):
    fits = [2 * (7 - x - y) + y for x in range(8) for y in range(8 - x) if 9 * x + 4 * y == a]
    return fits[0] if len(fits) == 1 else None


def check(a=30):
    ways = {(0, 0)}
    for _ in range(7):
        ways = {(p + u, q + v) for p, q in ways for u, v in ((9, 0), (0, 2), (4, 1))}
    fits = {q for p, q in ways if p == a}
    return fits.pop() if len(fits) == 1 else None

