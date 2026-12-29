"""ข้อ 3 — f(2) = 0 gives 2k + m = −6 and f(−1) = 3 gives k = m, so k = m = −2.

``check`` tries whole k and m."""
PARAMS = {'c': 4, 'rem': 3}
ANSWER = 4
VARIANTS = [{'rem': 6}, {'c': 10}]


def solve(c=4, rem=3):
    s, d = -(8 + c) / 2, rem + 1 - c    # 2k + m = s, k − m = d
    k = (s + d) / 3
    return abs(2 * k - d)


def check(c=4, rem=3):
    def f(x, k, m):
        return x ** 3 + k * x * x + m * x + c
    return next(abs(k + m) for k in range(-50, 51) for m in range(-50, 51) if f(2, k, m) == 0 and f(-1, k, m) == rem)
