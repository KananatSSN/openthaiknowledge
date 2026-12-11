"""ข้อ 6 — Σ(4n + 3) for n = 1 … 20 = 4 · 210 + 60 = 900.

The answer is the sum of the first N terms of pn + q. ``check`` adds them."""

PARAMS = {'p': 4, 'q': 3, 'N': 20}
ANSWER = 900
VARIANTS = [{'N': 7}, {'p': -2, 'q': 9}, {'p': 5, 'q': 0, 'N': 100}]


def solve(p=4, q=3, N=20):
    return p * N * (N + 1) // 2 + q * N


def check(p=4, q=3, N=20):
    return sum(p * n + q for n in range(1, N + 1))
