"""ข้อ 45 — (x − 2)² = 7, so x = 2 ± √7.

k(x − h)² − c = 0; the answer is (smaller, larger). ``check`` uses the expanded quadratic."""
import math

PARAMS = {'k': 3, 'h': 2, 'c': 21}
ANSWER = (2 - math.sqrt(7), 2 + math.sqrt(7))
VARIANTS = [{'c': 15}, {'h': -4}, {'k': 2, 'h': 1, 'c': 6}]


def solve(k=3, h=2, c=21):
    r = math.sqrt(c / k)
    return (h - r, h + r)


def check(k=3, h=2, c=21):
    p, q, r = k, -2 * k * h, k * h * h - c
    d = math.sqrt(q * q - 4 * p * r)
    return ((-q - d) / (2 * p), (-q + d) / (2 * p))
