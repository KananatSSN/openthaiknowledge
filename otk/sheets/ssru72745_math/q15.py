"""ข้อ 12.1 — 1 + 3 + ⋯ + (2n − 1) = n² (by induction: n² + (2n + 1) = (n + 1)²).

A proof item; the answer records the identity's value at n = N (N = 100). ``check`` adds the odd numbers.
"""

PARAMS = {"N": 100}
ANSWER = 10000
VARIANTS = [{"N": 1}, {"N": 7}, {"N": 2568}]
NOTE = "A proof by induction; recorded as the sum at n = 100."


def solve(N=100):
    return N * N


def check(N=100):
    return sum(2 * k - 1 for k in range(1, N + 1))
