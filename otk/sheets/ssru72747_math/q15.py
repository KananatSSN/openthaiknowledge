"""ข้อ 12.1 — 2 + 2² + ⋯ + 2ⁿ = 2ⁿ⁺¹ − 2 (induction: 2ⁿ⁺¹ − 2 + 2ⁿ⁺¹ = 2ⁿ⁺² − 2).

A proof item; the answer records the value at n = N (N = 20). ``check`` adds the powers.
"""

PARAMS = {"N": 20}
ANSWER = 2 ** 21 - 2
VARIANTS = [{"N": 1}, {"N": 5}, {"N": 64}]
NOTE = "A proof by induction; recorded as the sum at n = 20."


def solve(N=20):
    return 2 ** (N + 1) - 2


def check(N=20):
    return sum(2 ** k for k in range(1, N + 1))
