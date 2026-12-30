"""ข้อ 2 — The common factors are 2, 2 and 3. The answer is the option number.

``check`` tries every divisor; a and b are the numbers."""
from math import gcd

PARAMS = {'a': 24, 'b': 36}
ANSWER = 2
VARIANTS = [{'a': 24, 'b': 30}]


def solve(a=24, b=36):
    return (2 * 3, 2 * 2 * 3, 2 * 2 * 3 * 3, 2 * 2 * 2 * 3 * 3, 2 * 2 * 2 * 3 * 2 * 2 * 3 * 3).index(gcd(a, b)) + 1


def check(a=24, b=36):
    best = max(d for d in range(1, a + 1) if a % d == 0 and b % d == 0)
    return {6: 1, 12: 2, 36: 3, 72: 4, 864: 5}.get(best)

