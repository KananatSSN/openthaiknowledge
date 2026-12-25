"""ข้อ 18 — (2x − y)(5y − x) = 121, and only 1·121 gives a whole y: 9y = 243, y = 27 and x = 14.

121 is ``k``. The answer lists the pairs. ``solve`` splits k into factors; ``check`` tries all pairs."""
PARAMS = {'k': 121}
ANSWER = ((14, 27),)
VARIANTS = [{'k': 4}, {'k': 7}, {'k': 40}]


def solve(k):
    out = []
    for d in range(1, k + 1):                             # d = 2x − y, e = 5y − x
        if k % d == 0 and (d + 2 * (k // d)) % 9 == 0:
            y = (d + 2 * (k // d)) // 9
            out.append((5 * y - k // d, y))
    return tuple(sorted(p for p in out if p[0] > 0))


def check(k):
    return tuple((x, y) for x in range(1, 2 * k + 2) for y in range(1, 2 * k + 2) if 2 * x * x + 5 * y * y == 11 * x * y - k)
