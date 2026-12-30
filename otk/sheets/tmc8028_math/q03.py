"""ข้อ 3 — 8 · 8^(8⁸) = 8^(8⁸ + 1).

The answer is the option letter; ``check`` compares the powers as remainders for two large primes; k is the number of terms."""
PARAMS = {'k': 8}
ANSWER = 'A'
VARIANTS = [{'k': 1}, {'k': 64}]


def solve(k=8):
    # the exponent of 8 is 8⁸ + log₈ k
    e = next(i for i in range(5) if 8 ** i == k)
    return {8 ** 8 + 1: 'A', 16 ** 8: 'B', 8 ** 9: 'C', 64 ** 8: 'D', 2 * 8 ** 8: 'E'}.get(8 ** 8 + e, 'ไม่มี')


def check(k=8):
    exps = {'A': 8 ** 8 + 1, 'B': 16 ** 8, 'C': 8 ** 9, 'D': 64 ** 8, 'E': 2 * 8 ** 8}
    good = [n for n, e in exps.items() if all(pow(8, e, p) == k * pow(8, 8 ** 8, p) % p for p in (10 ** 9 + 7, 10 ** 18 + 9))]
    return good[0] if good else 'ไม่มี'

