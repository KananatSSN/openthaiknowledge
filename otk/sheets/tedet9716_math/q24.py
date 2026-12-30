"""ข้อ 24 — (2x + 1)(2y − 1) = 15 gives (1, 3), (2, 2) and (7, 1).

``check`` searches the pairs; c is the 15."""
PARAMS = {'c': 15}
ANSWER = 50
VARIANTS = [{'c': 21}]


def solve(c=15):
    return max(((d - 1) // 2) ** 2 + ((c // d + 1) // 2) ** 2 for d in range(3, c + 1) if c % d == 0)


def check(c=15):
    return max(x * x + y * y for x in range(1, 60) for y in range(1, 60) if (1 + x - y) ** 2 - (x + y) ** 2 == -c)

