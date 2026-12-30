"""ข้อ 13 — 720 boys, and 2/3 of them are 480.

``check`` tries the numbers; n is the 1200."""
PARAMS = {'n': 1200}
ANSWER = 480
VARIANTS = [{'n': 1500}]


def solve(n=1200):
    return n * 2 // 5


def check(n=1200):
    boys = next(b for b in range(n) if 2 * b == 3 * (n - b))
    return next(k for k in range(boys) if k == 2 * (boys - k))

