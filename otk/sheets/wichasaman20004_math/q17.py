"""ข้อ 17 — multiples of 2 or 5: 50 + 20 − 10 = 60; removing the 10 multiples of 10 leaves 50.

The answer is |S|. ``check`` tests every n."""

import math

PARAMS = {'N': 100, 'p': 2, 'q': 5}
ANSWER = 50
VARIANTS = [{'N': 1000}, {'p': 3, 'q': 4}, {'N': 77, 'p': 2, 'q': 7}]


def solve(N=100, p=2, q=5):
    L = math.lcm(p, q)
    return N // p + N // q - 2 * (N // L)


def check(N=100, p=2, q=5):
    L = math.lcm(p, q)
    return sum(1 for n in range(1, N + 1) if (n % p == 0 or n % q == 0) and n % L)
