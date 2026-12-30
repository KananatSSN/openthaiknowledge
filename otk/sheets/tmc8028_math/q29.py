"""ข้อ 29 — The sum is 1001(I + C) + 110(T + M): 5 divides I + C and 7 divides T + M. I = 9, T = 8, M = 6, C = 1: 9861.

``check`` goes through the numbers from the top; m is the 35."""
from itertools import permutations

PARAMS = {'m': 35}
ANSWER = 9861
VARIANTS = [{'m': 45}]


def solve(m=35):
    return max(1000 * i + 100 * t + 10 * k + c for i, t, k, c in permutations(range(10), 4)
               if i and c and (1001 * (i + c) + 110 * (t + k)) % m == 0)


def check(m=35):
    n = 9999
    while True:
        s = str(n)
        if len(set(s)) == 4 and s[3] != '0' and (n + int(s[3] + s[2] + s[1] + s[0])) % m == 0:
            return n
        n -= 1

