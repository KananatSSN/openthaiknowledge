"""ข้อ 64 — 2546 and 2²⁵⁴⁶ − 1 (a multiple of 3) are both composite: −1 + 2547 = 2546.

``check`` looks for a divisor of each number."""
PARAMS = {'n': 2546}
ANSWER = 2546
VARIANTS = [{'n': 2550}]


def solve(n=2546):
    # n even and more than 2, so 3 divides 2ⁿ − 1
    assert n % 2 == 0 and n > 2
    return -1 + (n + 1)


def check(n=2546):
    def f(k):
        if k == 2:
            return 1
        for d in range(2, 2000):
            if d * d > k:
                return 0
            if k % d == 0:
                return -1
        raise ValueError('undecided')
    return f(n) - (n + 1) * f(2 ** n - 1)
