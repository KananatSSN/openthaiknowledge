"""ข้อ 4 — y(|x| + 1) = x + 1, so y = (x + 1)/(|x| + 1) for every x: ก is wrong. y = 1 for every x ≥ 0, so r⁻¹ is not a function: ข is wrong.

The relation is |x|y + ky − x − 1 = 0 with ``k`` = 1. The answer is (ก, ข). ``check`` uses a grid of points.
For k ≤ 0 the domain leaves out x = ±k (when 0 = x + 1 fails there)."""
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = (False, False)
VARIANTS = [{'k': 2}, {'k': 0}, {'k': -1}]


def solve(k):
    # no y: |x| = −k with x ≠ −1; at x = −1 with k = −1 every y fits, so x = −1 stays in the domain
    left_out = {s * -k for s in (1, -1) if -k >= 0} - ({-1} if k == -1 else set())
    # y = (x + 1)/(|x| + k) rises on both sides of 0 only for k > 1; k = 1 is constant on x ≥ 0, 0 < k < 1 falls there,
    # k = 0 takes values over 1 on both sides and k = −1 is constant on x < 0
    return left_out == {-1}, k > 1


def check(k):
    xs = [Fraction(n, 6) for n in range(-60, 61)]
    has = lambda x: abs(x) + k != 0 or x + 1 == 0
    domain = [x for x in xs if has(x)]
    first = domain == [x for x in xs if x != -1]
    # the inverse is a function when each y has one x: solve for x on each side at many y
    second = True
    for n in range(-40, 41):
        y = Fraction(n, 7)
        found = set()
        for s in (1, -1):
            m = s * y - 1                                 # s·x·y + k·y − x − 1 = 0
            if m:
                x = (1 - k * y) / m
                if s * x >= 0:
                    found.add(x)
            elif k * y == 1:
                found |= {Fraction(s), Fraction(2 * s)}
        second &= len(found) <= 1
    return first, second
