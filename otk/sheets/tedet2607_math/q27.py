"""ข้อ 27 — (x − 10)(y − 10) = 100 has as many solutions as 100 has divisors.

``check`` searches the pairs; k is the 10."""
PARAMS = {'k': 10}
ANSWER = 9
VARIANTS = [{'k': 7}]


def solve(k=10):
    return sum(k * k % d == 0 for d in range(1, k * k + 1))


def check(k=10):
    return sum(x * k % (x - k) == 0 for x in range(k + 1, k + k * k + 1))

