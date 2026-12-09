"""ข้อ 32 — figure n has n(n + 1)/2 dots, a multiple of 3 exactly when n ≡ 0 or 2 (mod 3): 33 + 33 = 66 of the first 100.

The answer is the count. ``check`` counts the dots."""

PARAMS = {'N': 100, 'm': 3}
ANSWER = 66
VARIANTS = [{'N': 30}, {'m': 5}, {'N': 50, 'm': 4}]


def solve(N=100, m=3):
    good = [r for r in range(2 * m) if (r * (r + 1) // 2) % m == 0]
    full, rest = divmod(N, 2 * m)
    return full * len(good) + sum(1 for r in range(1, rest + 1) if r in good)


def check(N=100, m=3):
    return sum(1 for n in range(1, N + 1) if (n * (n + 1) // 2) % m == 0)
