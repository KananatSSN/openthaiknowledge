"""ข้อ 13 — The difference is 4a + 5 = 2025, so a = 505 and the sum is 5a + 10 = 2535.

``check`` tries the numbers; n is the 2025."""
PARAMS = {'n': 2025}
ANSWER = 2535
VARIANTS = [{'n': 2021}]


def solve(n=2025):
    return 5 * ((n - 5) // 4) + 10


def check(n=2025):
    for a in range(1, 5000):
        b, c, d, e = a + 1, a + 2, a + 3, a + 4
        if (a + c) * (a + e) - (a + b) * (a + d) == n:
            return a + b + c + d + e
    return None

