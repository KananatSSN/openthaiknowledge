"""ข้อ 4 — a₀ = 2, a₁ = 4, aₙ = 4aₙ₋₁ + aₙ₋₂: a₆ = 5778, which leaves 3 on division by 5.

The answer is the remainder. ``solve`` works mod 5 throughout; ``check`` computes a₆ in full.
"""

PARAMS = {"a0": 2, "a1": 4, "n": 6, "m": 5}
ANSWER = 3
VARIANTS = [{"n": 10}, {"m": 7}, {"a0": 1, "a1": 1, "n": 20}]


def solve(a0=2, a1=4, n=6, m=5):
    x, y = a0 % m, a1 % m
    for _ in range(n - 1):
        x, y = y, (4 * y + x) % m
    return y if n else x


def check(a0=2, a1=4, n=6, m=5):
    seq = [a0, a1]
    while len(seq) <= n:
        seq.append(4 * seq[-1] + seq[-2])
    return seq[n] % m
