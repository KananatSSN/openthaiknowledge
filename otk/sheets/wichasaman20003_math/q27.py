"""ข้อ 27 — f(√2)/√2 = Σ k · 2^(k − 1) = (N − 1)2ᴺ + 1 = 1 + 99 · 2¹⁰⁰.

The answer is f(√t)/√t for f = Σ_{k=1}^N k x^(2k − 1) with t a whole number. ``check`` adds the terms."""

PARAMS = {'N': 100, 't': 2}
ANSWER = 1 + 99 * 2 ** 100
VARIANTS = [{'N': 5}, {'N': 20, 't': 3}, {'N': 1}]


def solve(N=100, t=2):
    # Σ k t^(k−1) = (1 − (N+1)tᴺ + N t^(N+1))/(1 − t)²
    return (1 - (N + 1) * t ** N + N * t ** (N + 1)) // (1 - t) ** 2


def check(N=100, t=2):
    return sum(k * t ** (k - 1) for k in range(1, N + 1))
