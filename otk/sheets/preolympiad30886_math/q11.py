"""ข้อ 11 — HCF 1 is exactly what makes A/B a lowest-terms fraction; A + B can be odd (1 + 2).

A and B always share the factor 1, so ข is false as printed. The answer lists what holds for every
coprime A, B ≤ n. ``check`` lists the common factors."""
import math
from fractions import Fraction

PARAMS = {'n': 10}
ANSWER = 'ก'
VARIANTS = [{'n': 4}, {'n': 7}, {'n': 15}]


def solve(n=10):
    pairs = [(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if math.gcd(a, b) == 1]
    lowest = all(Fraction(a, b).numerator == a for a, b in pairs)
    no_common = all(math.gcd(a, b) == 0 for a, b in pairs)      # 1 is always a common factor
    even = all((a + b) % 2 == 0 for a, b in pairs)
    truth = {'ก': lowest, 'ข': no_common, 'ค': even, 'ง': lowest and no_common and even}
    return ', '.join(k for k, t in truth.items() if t)


def check(n=10):
    def common(a, b):
        return [d for d in range(1, a + 1) if a % d == 0 and b % d == 0]

    pairs = [(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if common(a, b) == [1]]
    facts = [all(not any(a % d == b % d == 0 for d in range(2, n + 1)) for a, b in pairs),
             all(not common(a, b) for a, b in pairs), all((a + b) % 2 == 0 for a, b in pairs)]
    facts.append(all(facts))
    return ', '.join(k for k, t in zip('กขคง', facts) if t)
