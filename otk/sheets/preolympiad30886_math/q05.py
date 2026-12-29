"""ข้อ 5 — 6 and −9 add to −3 and multiply to −54; gcd(6, 9) = 3.

``check`` searches integers."""
import math

PARAMS = {'s': -3, 'p': -54}
ANSWER = 3
VARIANTS = [{'s': 2, 'p': -48}, {'s': 1, 'p': -20}, {'s': 5, 'p': -50}]


def solve(s=-3, p=-54):
    d = math.isqrt(s * s - 4 * p)
    return math.gcd((s + d) // 2, (s - d) // 2)


def check(s=-3, p=-54):
    a = next(a for a in range(-100, 101) if a * (s - a) == p)
    return max(g for g in range(1, 101) if a % g == 0 and (s - a) % g == 0)
