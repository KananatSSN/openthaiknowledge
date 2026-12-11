"""ข้อ 6 — 1/log_b N = log_N b, so the sum is log₁₀₀ 2 + log₁₀₀ 5 = log₁₀₀ 10 = 1/2.

The answer is 1/log_p N + 1/log_q N. ``solve`` uses log_N(pq) exactly when pq is a power of N's root;
``check`` evaluates in floating point."""

import math

PARAMS = {'p': 2, 'q': 5, 'N': 100}
ANSWER = 0.5
VARIANTS = [{'N': 1000}, {'p': 3, 'q': 9, 'N': 27}, {'p': 4, 'q': 8, 'N': 2}]


def solve(p=2, q=5, N=100):
    return math.log(p * q) / math.log(N)


def check(p=2, q=5, N=100):
    return 1 / math.log(N, p) + 1 / math.log(N, q)
