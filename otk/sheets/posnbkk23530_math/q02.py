"""ข้อ 2 — n leaves remainder 24 exactly when n | 2000 and n > 24; 2000 = 2⁴·5³ has 20 divisors, 12 of them above 24.

The answer is |A| for N and remainder r. ``check`` tries every n."""

PARAMS = {'N': 2024, 'r': 24}
ANSWER = 12
VARIANTS = [{'r': 4}, {'N': 1000, 'r': 10}, {'N': 3600, 'r': 0}]


def solve(N=2024, r=24):
    m = N - r
    return sum(1 for d in range(1, m + 1) if m % d == 0 and d > r)


def check(N=2024, r=24):
    return sum(1 for n in range(1, N + 1) if N % n == r)
