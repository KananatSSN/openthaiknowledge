"""ข้อ 29 — 14 + (−3) = 11 and 14·(−3) = −42, so {a, b} = {14, −3}, printed as a = 14, b = −3.

The answer is (larger, smaller). ``check`` searches the integers."""
import math

PARAMS = {'s': 11, 'p': -42}
ANSWER = (14, -3)
VARIANTS = [{'s': -1}, {'s': 9, 'p': 20}, {'s': -11, 'p': 30}]


def solve(s=11, p=-42):
    d = math.isqrt(s * s - 4 * p)
    return ((s + d) // 2, (s - d) // 2)


def check(s=11, p=-42):
    return next((a, b) for a in range(100, -101, -1) for b in range(-100, 101) if a + b == s and a * b == p)
