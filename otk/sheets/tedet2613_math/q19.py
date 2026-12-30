"""ข้อ 19 — 250 children are five times 50.

``check`` tries all numbers of pictures; n is the number 250."""
PARAMS = {'n': 250}
ANSWER = 5
VARIANTS = [{'n': 320}]


def solve(n=250):
    return n // 50


def check(n=250):
    best = min((a + b, a) for a in range(20) for b in range(100) if 50 * a + 10 * b == n)
    return best[1]

