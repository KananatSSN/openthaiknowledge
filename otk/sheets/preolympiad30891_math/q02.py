"""ข้อ 2 — Only 9 = 3² is a perfect square.

``check`` uses the odd-number sum 1 + 3 + 5 + …"""
import math

PARAMS = {'options': (5, 7, 9, 15)}
ANSWER = 9
VARIANTS = [{'options': (12, 16, 20, 24)}, {'options': (49, 50, 51, 52)}, {'options': (2, 3, 6, 121)}]


def solve(options=(5, 7, 9, 15)):
    return next(n for n in options if math.isqrt(n) ** 2 == n)


def check(options=(5, 7, 9, 15)):
    def square(n):
        odd = 1
        while n > 0:
            n, odd = n - odd, odd + 2
        return n == 0

    return next(n for n in options if square(n))
