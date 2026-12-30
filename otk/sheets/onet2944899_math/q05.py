"""ข้อ 5 — A : B : C = 1 : 10 : 15, so B has 10/26 of 1300: 500.

``check`` tries the numbers of A; n is the 1300."""
PARAMS = {'n': 1300}
ANSWER = 500
VARIANTS = [{'n': 1560}]


def solve(n=1300):
    return n * 10 // 26


def check(n=1300):
    return next(10 * a for a in range(1, n) if a + 10 * a + 10 * a * 3 // 2 == n)

