"""ข้อ 1.1 — 1·3 + 3·5 + ⋯ + (2n − 1)(2n + 1) = Σ(4k² − 1) = (n/3)(2n + 1)(2n + 2) − n.

A proof by induction; the answer records the value at n = N (N = 50). ``check`` adds the products.
"""

PARAMS = {"N": 50}
ANSWER = 171650
VARIANTS = [{"N": 1}, {"N": 7}, {"N": 2564}]
NOTE = "A proof by induction; recorded as the sum at n = 50."


def solve(N=50):
    return N * (2 * N + 1) * (2 * N + 2) // 3 - N


def check(N=50):
    return sum((2 * k - 1) * (2 * k + 1) for k in range(1, N + 1))
