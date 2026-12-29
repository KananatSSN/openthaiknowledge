"""ข้อ 32 — (a + 2d)² = a(a + 5d) gives a = 4d, 19d = 57, d = 3, a = 12; n² + 7n = 1470, n = 35.

``check`` searches for the progression and adds terms (d = 0 gives 19n, never 2205)."""
from math import sqrt

PARAMS = {'S': 2205}
ANSWER = 35
VARIANTS = [{'S': 810}]


def solve(S=2205):
    d = 57 / 19
    a = 4 * d
    return (-(2 * a - d) + sqrt((2 * a - d) ** 2 + 8 * d * S)) / (2 * d)


def check(S=2205):
    a, d = next((a, d) for d in range(1, 30) for a in range(-100, 100)
                if (a + 2 * d) ** 2 == a * (a + 5 * d) and 3 * a + 7 * d == 57)
    n = total = 0
    while total < S:
        total += a + n * d
        n += 1
    assert total == S
    return n
