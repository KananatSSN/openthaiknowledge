"""ข้อ 19 — 1 + … + 67 = 2278, so H's complement sums to 6: {6}, {1, 5}, {2, 4}, {1, 2, 3}: 4 subsets.

The answer is the count for {1, …, n} and target T. ``solve`` counts sets of distinct parts summing to the complement; ``check`` runs a
subset-sum table on T."""

PARAMS = {'n': 67, 'T': 2272}
ANSWER = 4
VARIANTS = [{'T': 2268}, {'n': 20, 'T': 200}, {'n': 30, 'T': 450}]


def solve(n=67, T=2272):
    from functools import lru_cache
    rest = n * (n + 1) // 2 - T
    @lru_cache(None)
    def ways(m, mx):
        if m == 0:
            return 1
        return sum(ways(m - k, k - 1) for k in range(1, min(m, mx) + 1))
    return ways(rest, n)


def check(n=67, T=2272):
    dp = [0] * (T + 1)
    dp[0] = 1
    for k in range(1, n + 1):
        for s_ in range(T, k - 1, -1):
            dp[s_] += dp[s_ - k]
    return dp[T]
