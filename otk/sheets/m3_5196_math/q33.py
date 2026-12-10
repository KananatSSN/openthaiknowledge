"""ข้อ 33 — n(n + 1) = 90 with n > 0 gives 9 and 10 (option 2).

The answer is the pair for product N. ``check`` tries n."""

PARAMS = {'N': 90}
ANSWER = (9, 10)
VARIANTS = [{'N': 132}, {'N': 56}, {'N': 380}]


def solve(N=90):
    import math
    n = (math.isqrt(1 + 4 * N) - 1) // 2
    assert n * (n + 1) == N
    return (n, n + 1)


def check(N=90):
    for n in range(1, 10000):
        if n * (n + 1) == N:
            return (n, n + 1)
    return None
