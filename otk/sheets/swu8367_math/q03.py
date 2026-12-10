"""ข้อ 3 — ten consecutive numbers adding to 115 run from 7 to 16; the primes among them, 7, 11 and 13, add to 31.

The answer is the primes' sum. ``check`` tries every start."""

from fractions import Fraction

PARAMS = {'k': 10, 'total': 115}
ANSWER = 31
VARIANTS = [{'total': 155}, {'k': 5, 'total': 65}, {'total': 255}]


def solve(k=10, total=115):
    first = Fraction(total - k * (k - 1) // 2, k)
    assert first.denominator == 1
    isp = lambda n: n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))
    return sum(n for n in range(int(first), int(first) + k) if isp(n))


def check(k=10, total=115):
    for a in range(-100, 1000):
        nums = list(range(a, a + k))
        if sum(nums) == total:
            return sum(n for n in nums if n > 1 and all(n % q for q in range(2, n)))
    return None
