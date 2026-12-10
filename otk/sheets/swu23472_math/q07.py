"""ข้อ 7 — (n + 1)!/(n − 2)! = (n + 1)n(n − 1) = 5040/24 = 210 = 7 × 6 × 5, so n = 6 with 2 prime factors.

The answer is the number of prime factors of n. ``check`` computes the factorials."""

from fractions import Fraction

PARAMS = {'num': 5040, 'den': 24}
ANSWER = 2
VARIANTS = [{'num': 17280}, {'num': 23760}, {'num': 41184}]
NOTE = 'Variants keep the quotient a product of three consecutive numbers (n = 9, 10, 12).'


def solve(num=5040, den=24):
    target = Fraction(num, den)
    n = 2
    while (n + 1) * n * (n - 1) < target:
        n += 1
    assert (n + 1) * n * (n - 1) == target
    return len({p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p))})


def check(num=5040, den=24):
    import math
    for n in range(2, 200):
        if Fraction(math.factorial(n + 1), math.factorial(n - 2)) == Fraction(num, den):
            m, p, ps = n, 2, set()
            while m > 1:
                while m % p == 0:
                    ps.add(p)
                    m //= p
                p += 1
            return len(ps)
    return None
