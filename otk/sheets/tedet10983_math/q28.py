"""ข้อ 28 — 39/36.

``check`` solves the inequality; n is the first denominator."""
PARAMS = {'n': 131}
ANSWER = 20
VARIANTS = [{'n': 152}]


def solve(n=131):
    k = 1
    while 2 * k - 1 < n - 5 * (k - 1):
        k += 1
    return k


def check(n=131):
    # 2k − 1 ≥ n + 5 − 5k
    return -(-(n + 6) // 7)

