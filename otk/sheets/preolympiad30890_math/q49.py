"""ข้อ 49 — 16 even numbers and 25, 35, 45 out of 31: 19/31.

Integers from lo to hi, even or divisible by m. ``solve`` uses inclusion–exclusion, ``check`` lists."""
from fractions import Fraction

PARAMS = {'lo': 20, 'hi': 50, 'm': 5}
ANSWER = Fraction(19, 31)
VARIANTS = [{'m': 7}, {'lo': 11, 'hi': 40}, {'lo': 1, 'hi': 99, 'm': 3}]


def solve(lo=20, hi=50, m=5):
    def multiples(d):
        return hi // d - (lo - 1) // d

    return Fraction(multiples(2) + multiples(m) - multiples(2 * m), hi - lo + 1)


def check(lo=20, hi=50, m=5):
    numbers = range(lo, hi + 1)
    return Fraction(sum(1 for n in numbers if n % 2 == 0 or n % m == 0), len(numbers))
