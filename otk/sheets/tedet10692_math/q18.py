"""ข้อ 18 — 8 bags of 3 and 9 bags of 4.

``check`` lists all ways; n is the 60 balls."""
PARAMS = {'n': 60}
ANSWER = 8
VARIANTS = [{'n': 84}]


def solve(n=60):
    return min((abs(a - (n - 3 * a) // 4), a) for a in range(n // 3 + 1) if (n - 3 * a) % 4 == 0)[1]


def check(n=60):
    ways = [(a, b) for a in range(n + 1) for b in range(n + 1) if 3 * a + 4 * b == n]
    ways.sort(key=lambda w: abs(w[0] - w[1]))
    assert len(ways) == 1 or abs(ways[0][0] - ways[0][1]) < abs(ways[1][0] - ways[1][1])
    return ways[0][0]

