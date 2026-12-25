"""ข้อ 12 — 2^(1/2) is irrational, 1ˣ = 1, (√2)² = 2 and (√2)^(log₂ 9) = 3: no sentence always holds.

``s`` and ``r`` say what those numbers may be. The answer is how many of the four sentences hold. ``check`` looks for counterexamples."""
import math
from fractions import Fraction

PARAMS = {'s': 'any', 'r': 'any'}
ANSWER = 0
VARIANTS = [{'s': 'whole'}, {'s': 'one'}, {'r': 'one'}]


def solve(s, r):
    return (s != 'any' or r == 'one') + (s == 'one')


def check(s, r):
    S = {'any': [Fraction(p, q) for p in range(1, 7) for q in range(1, 5)], 'whole': range(1, 7), 'one': (1,)}[s]
    R = {'any': range(1, 10), 'one': (1,)}[r]

    def rational(n, e):                                   # is n^e rational, for whole n and a fraction e?
        e = Fraction(e)
        v = n ** e.numerator
        root = round(v ** (1 / e.denominator))
        return root ** e.denominator == v
    first = all(rational(n, e) for n in R for e in S)
    # 1ˣ = 1; and 2 to the irrational log₂ 3 is 3
    second = not (1 in R or abs(2 ** math.log2(3) - 3) < 1e-12)
    third = all(not rational(n, Fraction(1, 2) * e) for n in (2, 3, 5) for e in S)
    fourth = abs(math.sqrt(2) ** math.log2(9) - 3) > 1e-9
    return first + second + third + fourth
