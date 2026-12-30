"""ข้อ 29 — After 198 times A has 332, B 134 and C 134; then A gives 199 and B gives 200 on.

``check`` plays all 200 times; n is the 200."""
PARAMS = {'n': 200}
ANSWER = 334
VARIANTS = [{'n': 100}]


def solve(n=200):
    k = n // 3
    marbles = [200 + 2 * k, 200 - k, 200 - k]
    for t in range(3 * k + 1, n + 1):
        marbles[(t - 1) % 3] -= t
        marbles[t % 3] += t
    return max(marbles)


def check(n=200):
    have = {'A': 200, 'B': 200, 'C': 200}
    pairs = ('AB', 'BC', 'CA')
    for t in range(1, n + 1):
        a, b = pairs[(t - 1) % 3]
        have[a], have[b] = have[a] - t, have[b] + t
    return max(have.values())

