"""ข้อ 24 — 6 sums are 91 + 5 · middle, so 13 in the middle gives 26.

``check`` pairs the other numbers; n is the number of circles."""
PARAMS = {'n': 13}
ANSWER = 26
VARIANTS = [{'n': 9}]


def solve(n=13):
    lines = (n - 1) // 2
    return max((n * (n + 1) // 2 + (lines - 1) * c) // lines for c in range(1, n + 1) if (n * (n + 1) // 2 + (lines - 1) * c) % lines == 0)


def check(n=13):
    best = 0
    for c in range(1, n + 1):
        rest = set(range(1, n + 1)) - {c}
        for s in range(3 * n):
            if all(s - c - x in rest and s - c - x != x for x in rest):
                best = max(best, s)
    return best

