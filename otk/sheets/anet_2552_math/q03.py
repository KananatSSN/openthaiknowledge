"""ข้อ 3 — 14351 − 14097 = 254 and n = 127. The remainders are 8, 17, 26 and 35: only 17 is prime.

``a`` and ``b`` are the two numbers. The answer lists the choices with a prime remainder. ``check`` tries every divisor."""
from math import gcd

PARAMS = {'a': 14097, 'b': 14351}
ANSWER = (2,)
VARIANTS = [{'a': 100, 'b': 50}, {'a': 21, 'b': 28}, {'a': 60, 'b': 45}]


def solve(a, b):
    n = gcd(a, b)
    prime = lambda m: m > 1 and all(m % d for d in range(2, int(m ** 0.5) + 1))
    return tuple(i for i, v in enumerate((135, 144, 153, 162), 1) if prime(v % n))


def check(a, b):
    n = max(d for d in range(1, min(a, b) + 1) if a % d == 0 and b % d == 0)
    return tuple(i for i, v in enumerate((135, 144, 153, 162), 1) if sum((v % n) % d == 0 for d in range(1, v % n + 1)) == 2)
