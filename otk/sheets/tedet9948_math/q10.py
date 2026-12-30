"""ข้อ 10 — 17 occurs 118 + 6 times and 13 more often.

``check`` counts the factors number by number; n is the 2,022."""
PARAMS = {'n': 2022}
ANSWER = 124
VARIANTS = [{'n': 1500}]


def solve(n=2022):
    return n // 17 + n // 289 + n // 4913


def check(n=2022):
    found = {13: 0, 17: 0}
    for k in range(1, n + 1):
        for p in found:
            x = k
            while x % p == 0:
                x //= p
                found[p] += 1
    return min(found.values())

