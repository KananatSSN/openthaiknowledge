"""ข้อ 29 — a_n = (1/√3)ⁿ is a convergent geometric series, b_n = n/2 grows: option 2.

``check`` compares partial sums; q is the base 3 of the power in a_n."""
from math import exp, log

PARAMS = {'q': 3}
ANSWER = '2'
VARIANTS = [{'q': 1 / 3}]


def solve(q=3):
    return '2' if q > 1 else '4'


def check(q=3):
    def settles(f):
        parts = [sum(f(n) for n in range(1, N + 1)) for N in (100, 200, 400)]
        return abs(parts[2] - parts[1]) < 1e-6 and abs(parts[1] - parts[0]) < 1e-6

    def a(n):
        return exp(0.5 * -n * log(q))

    def b(n):
        return log(a(n)) / log(1 / 3)
    return {(True, True): '1', (True, False): '2', (False, True): '3', (False, False): '4'}[settles(a), settles(b)]
