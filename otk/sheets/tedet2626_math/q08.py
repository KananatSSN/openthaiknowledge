"""ข้อ 8 — 120 − 9 · 2.

``check`` glues the sheets one by one; n is the 10 sheets."""
PARAMS = {'n': 10}
ANSWER = 102
VARIANTS = [{'n': 7}]


def solve(n=10):
    return 12 * n - 2 * (n - 1)


def check(n=10):
    end = 12
    for _ in range(n - 1):
        end = end - 2 + 12
    return end

