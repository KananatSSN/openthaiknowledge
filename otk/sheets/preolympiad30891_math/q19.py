"""ข้อ 19 — The numbers are 6 and −2, whose absolute values have HCF 2.

a + b = s, ab = p. ``check`` searches the integers."""
import math

PARAMS = {'s': 4, 'p': -12}
ANSWER = 2
VARIANTS = [{'s': -3, 'p': -54}, {'s': 1, 'p': -20}, {'s': 6, 'p': -72}]


def solve(s=4, p=-12):
    d = math.isqrt(s * s - 4 * p)
    return math.gcd((s + d) // 2, (s - d) // 2)


def check(s=4, p=-12):
    return next(math.gcd(a, s - a) for a in range(-100, 101) if a * (s - a) == p)
