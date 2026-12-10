"""ข้อ 2.2 — the left side is −2^(2n−1)/|n − 1| and the right −2^(2n−2)/3, so |n − 1| = 6: n = 7 or −5, sum 2.

The answer is the sum of the integer solutions. ``check`` evaluates the original equation with floats."""

PARAMS = {'k': 3}
ANSWER = 2
VARIANTS = [{'k': 5}, {'k': 2}, {'k': 7}]
NOTE = 'Variants replace (−3)⁻¹ by (−k)⁻¹.'


def solve(k=3):
    return (1 + 2 * k) + (1 - 2 * k)


def check(k=3):
    sols = []
    for n in range(-60, 61):
        if n == 1:
            continue
        lhs = -(8 ** ((2 * n - 1) / 3)) / abs(n - 1)
        rhs = 2.0 ** (2 * (n - 1)) * (-1 / k)
        if abs(lhs - rhs) <= 1e-9 * abs(rhs):
            sols.append(n)
    return sum(sols)
