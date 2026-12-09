"""ข้อ 25 — xy = 4x + y + 12 is (x − 1)(y − 4) = 16; x − 1 = 1 or 16 gives x + y = 22, the most.

The answer is the largest x + y. ``abc`` = (a, b, c) for xy = ax + by + c. ``solve`` uses the divisors; ``check`` searches."""

PARAMS = {'abc': (4, 1, 12)}
ANSWER = 22
VARIANTS = [{'abc': (2, 3, 6)}, {'abc': (1, 1, 0)}, {'abc': (4, 1, 20)}]


def solve(abc=(4, 1, 12)):
    a, b, c = abc
    N = c + a * b                          # (x − b)(y − a) = N
    best = None
    for d in range(1, N + 1):
        if N % d == 0 and b + d > 0 and a + N // d > 0:
            best = max(best or 0, b + d + a + N // d)
    return best


def check(abc=(4, 1, 12)):
    a, b, c = abc
    lim = c + a * b + a + b + 2
    return max((x + y for x in range(1, lim + 1) for y in range(1, lim + 1) if x * y == a * x + b * y + c), default=None)
