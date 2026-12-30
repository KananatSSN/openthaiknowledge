"""ข้อ 28 — (m − 15)(n − 15) = 225 has one pair for each of the 9 positive divisors of 225.

``check`` searches for the pairs; N replaces 15."""
PARAMS = {'N': 15}
ANSWER = 9
VARIANTS = [{'N': 12}]


def solve(N=15):
    return sum(N * N % d == 0 for d in range(1, N * N + 1))


def check(N=15):
    # n = mN/(m − N)
    return sum(m * N % (m - N) == 0 for m in range(N + 1, N * N + N + 1))
