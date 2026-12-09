"""ข้อ 21 — a² − b² = (a − b)(a + b) = 1155 = 3·5·7·11 with b > 0: each of the 8 factor pairs d < e (both odd) gives one a: 8.

The answer is the number of a. ``check`` tries every a.
"""

from math import isqrt

PARAMS = {"N": 1155}
ANSWER = 8
VARIANTS = [{"N": 15}, {"N": 96}, {"N": 45}]


def solve(N=1155):
    return sum(1 for d in range(1, isqrt(N) + 1) if N % d == 0 and d * d < N and (d + N // d) % 2 == 0)


def check(N=1155):
    out = 0
    for a in range(1, N + 1):
        b2 = a * a - N
        out += b2 > 0 and isqrt(b2) ** 2 == b2
    return out
