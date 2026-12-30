"""ข้อ 18 — 7 and 9.

``check`` crosses out all pairs; n is the 10 cards."""
PARAMS = {'n': 10}
ANSWER = 16
VARIANTS = [{'n': 14}]


def solve(n=10):
    return sum(v for v in range(1, n + 1) if v % 2 and 2 * v > n)


def check(n=10):
    stay = set()
    for v in range(1, n + 1):
        if v + v <= n:
            stay |= {v, v + v}
    return sum(set(range(1, n + 1)) - stay)

