"""ข้อ 22 — 1 + i² = 1 + i⁶ = 0, so (1 + i)ᵐ must be real: m = 2020 at most and the sum is 2023 + 2020 + 2023 = 6066, none of A–D.

``check`` follows the powers of 1 + i; n is the largest number allowed."""
PARAMS = {'n': 2023}
ANSWER = 6066
VARIANTS = [{'n': 2022}]


def solve(n=2023):
    return 2 * n + n // 4 * 4


def check(n=2023):
    a, b, best = 1, 0, 0
    for m in range(1, n + 1):
        a, b = a - b, a + b
        if b == 0:
            best = m
    return n + best + n
