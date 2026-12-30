"""ข้อ 26 — n divides 2548 = 2² · 7² · 13 and is composite and greater than 7; the smallest is 14, so each child gets 182.

``check`` shares the sweets out; sweets is the 2555."""
PARAMS = {'sweets': 2555}
ANSWER = 182
VARIANTS = [{'sweets': 2557}]


def solve(sweets=2555):
    m = sweets - 7
    return next(m // n for n in range(8, m + 1) if m % n == 0 and any(n % d == 0 for d in range(2, n)))


def check(sweets=2555):
    best = 0
    for each in range(1, sweets):
        n = (sweets - 7) // each
        if n * each + 7 == sweets and n > 7 and sum(n % d == 0 for d in range(1, n + 1)) > 2:
            best = max(best, each)
    return best

