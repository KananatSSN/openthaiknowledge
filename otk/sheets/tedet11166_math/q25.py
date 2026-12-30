"""ข้อ 25 — 573/571.

``check`` solves the inequality; n is the first denominator."""
PARAMS = {'n': 1000}
ANSWER = 144
VARIANTS = [{'n': 993}]


def solve(n=1000):
    k = 1
    while 4 * k - 3 <= n - 3 * (k - 1):
        k += 1
    return k


def check(n=1000):
    # 7 k > n + 6
    return (n + 6) // 7 + 1

