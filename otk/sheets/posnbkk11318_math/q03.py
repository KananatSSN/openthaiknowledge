"""ข้อ 3 — n = 60m with 3 ∤ m; lcm(n, 180) = 180m = 2²·3²·5·m is a square exactly when m = 5t²; n = 300t² ≤ 2026 gives 300 and 1200
(t = 2 keeps 3 ∤ m): the sum is 1500.

The answer is the sum of n ≤ N with gcd(n, 180) = g and lcm a square. ``check`` tries every n."""

PARAMS = {'N': 2026, 'g': 60}
ANSWER = 1500
VARIANTS = [{'N': 5000}, {'N': 20000}, {'g': 30, 'N': 3000}]
NOTE = 'The solve walks n = g·m and tests gcd(m, 180/g) and 180m; the check tests gcd and lcm for every n.'


def solve(N=2026, g=60):
    import math
    sq = lambda v: math.isqrt(v) ** 2 == v
    tot = 0
    m = 1
    while g * m <= N:
        if math.gcd(m, 180 // g) == 1 and sq(180 * m):
            tot += g * m
        m += 1
    return tot


def check(N=2026, g=60):
    import math
    tot = 0
    for n in range(1, N + 1):
        if math.gcd(n, 180) == g:
            L = n * 180 // g
            if math.isqrt(L) ** 2 == L:
                tot += n
    return tot
