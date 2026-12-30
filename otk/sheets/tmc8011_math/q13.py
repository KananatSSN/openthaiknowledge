"""ข้อ 13 — 2023 = 7 · 17² has the divisor pairs 1·2023, 7·289, 17·119; any non-empty choice of pairs works: 2³ − 1 = 7.

``check`` lists the subsets of the divisors; n is the 2023."""
PARAMS = {'n': 2023}
ANSWER = 7
VARIANTS = [{'n': 2025}]


def solve(n=2023):
    d = [k for k in range(1, n + 1) if n % k == 0]
    return 2 ** ((len(d) + 1) // 2) - 1


def check(n=2023):
    d = [k for k in range(1, n + 1) if n % k == 0]
    where = {v: i for i, v in enumerate(d)}
    swap = [where[n // v] for v in d]
    return sum(all(not mask >> i & 1 or mask >> swap[i] & 1 for i in range(len(d))) for mask in range(1, 2 ** len(d)))
