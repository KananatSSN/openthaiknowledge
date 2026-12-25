"""ข้อ 49 — going up with (ค): 1 ⊗ 1 = 5, 2 ⊗ 1 = 10, 3 ⊗ 2 = 30, 5 ⊗ 3 = 75, 8 ⊗ 5 = 200. Then 200 ⊗ 100 = 2(100 ⊗ 100) = 208.

``nums`` are the 8, 5 and 100. ``solve`` uses a ⊗ b = (ab/g²)(g + 4) with g the gcd; ``check`` applies the three rules."""
from fractions import Fraction
from math import gcd

PARAMS = {'nums': (8, 5, 100)}
ANSWER = 208
VARIANTS = [{'nums': (3, 3, 21)}, {'nums': (2, 1, 15)}, {'nums': (4, 6, 9)}]


def solve(nums):
    def op(a, b):
        g = gcd(a, b)
        return a * b // (g * g) * (g + 4)
    return op(op(nums[0], nums[1]), nums[2])


def check(nums):
    def op(a, b):
        if a == b:
            return Fraction(a + 4)
        if a > b:
            a, b = b, a
        return Fraction(b, b - a) * op(a, b - a)          # a ⊗ (a + c) = ((a + c)/c)(a ⊗ c)
    first = op(nums[0], nums[1])
    assert first.denominator == 1
    return op(int(first), nums[2])
