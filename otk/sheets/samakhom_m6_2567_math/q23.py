"""ข้อ 23 — nᵢ is how often the root xᵢ comes, and the nᵢ add to at most 2567; the product is greatest with 855 threes and a 2: k = 856.

``n`` is the 2567. (With n = 3m + 1 two values of k would tie.) ``check`` builds the best products step by step."""
PARAMS = {'n': 2567}
ANSWER = 856
VARIANTS = [{'n': 8}, {'n': 9}, {'n': 101}]


def solve(n):
    assert n % 3 != 1
    return -(-n // 3)


def check(n):
    best = [(1, {0})]                                     # for each degree: the product and the numbers of roots giving it
    for m in range(1, n + 1):
        options = [(best[m - k][0] * k, {c + 1 for c in best[m - k][1]}) for k in range(1, min(m, 9) + 1)]
        if m >= 2:
            options.append(best[m - 2])                   # a pair of roots that are not real
        top = max(v for v, _ in options)
        best.append((top, set().union(*(s for v, s in options if v == top))))
    counts = best[n][1]
    return max(counts) if len(counts) == 1 else None
