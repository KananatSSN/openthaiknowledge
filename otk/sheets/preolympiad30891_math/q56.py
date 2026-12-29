"""ข้อ 56 — x + y = 4 and x − y = 0 give x = y = 2, so 25 + 25 = 50.

2^(x+y) = 2ˢ and 4^(x−y) = 4ᵈ. ``check`` searches integers."""

PARAMS = {'s': 4, 'd': 0}
ANSWER = 50
VARIANTS = [{'s': 6}, {'d': 2}, {'s': 5, 'd': 1}]


def solve(s=4, d=0):
    x = (s + d) // 2
    return 5 ** x + 5 ** (s - x)


def check(s=4, d=0):
    x, y = next((x, y) for x in range(20) for y in range(20)
                if 2 ** (x + y) == 2 ** s and 4 ** x == 4 ** d * 4 ** y)
    return 5 ** x + 5 ** y
