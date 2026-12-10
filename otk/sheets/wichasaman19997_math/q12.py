"""ข้อ 12 — k! is a multiple of 5 from k = 5 on, so the sum is ≡ 1 + 2 + 6 + 24 = 33 ≡ 3 (mod 5), and 3² ≡ 4.

The answer is (Σ_{k=1}^{n} k!)ᵖ mod m. ``check`` computes the whole number."""

from math import factorial

PARAMS = {'n': 10, 'm': 5, 'p': 2}
ANSWER = 4
VARIANTS = [{'p': 3}, {'m': 7}, {'n': 20, 'm': 6, 'p': 1}]


def solve(n=10, m=5, p=2):
    # Only k! with k < (the smallest k for which m | k!) survive.
    s, f = 0, 1
    for k in range(1, n + 1):
        f = f * k % m
        if f == 0:
            break
        s += f
    return pow(s % m, p, m)


def check(n=10, m=5, p=2):
    return sum(factorial(k) for k in range(1, n + 1)) ** p % m
