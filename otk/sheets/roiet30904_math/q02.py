"""ข้อ 2 — A = the largest divisor of 247 and 143 (13); B = lcm(28, 42, 56) + 1 = 169; C = the divisors of A·B = 13³ (4). Of A + B = 179,
A − C = 17, B + C = 173 and B − A = 117, only B + C = 173 holds (option 3).

The answer is the true option. ``solve`` uses gcd and lcm; ``check`` searches each number directly.
"""

from math import gcd, lcm

PARAMS = {"claims": ((1, 179), (2, 17), (3, 173), (4, 117))}
ANSWER = 3
VARIANTS = [{"claims": ((1, 182), (2, 9), (3, 1), (4, 156))}, {"claims": ((1, 1), (2, 9), (3, 2), (4, 3))},
            {"claims": ((1, 1), (2, 2), (3, 3), (4, 156))}]


def _pick(A, B, C, claims):
    vals = {1: A + B, 2: A - C, 3: B + C, 4: B - A}
    hits = [k for k, v in claims if vals[k] == v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def solve(claims=((1, 179), (2, 17), (3, 173), (4, 117))):
    A = gcd(250 - 3, 150 - 7)
    B = lcm(28, 42, 56) + 1
    n = A * B
    C = sum(1 for d in range(1, n + 1) if n % d == 0)
    return _pick(A, B, C, claims)


def check(claims=((1, 179), (2, 17), (3, 173), (4, 117))):
    A = max(d for d in range(8, 251) if 250 % d == 3 and 150 % d == 7)
    B = next(n for n in range(2, 10 ** 5) if all(n % k == 1 for k in (28, 42, 56)))
    n = A * B
    C = 2 * sum(1 for d in range(1, int(n ** 0.5) + 1) if n % d == 0) - (int(n ** 0.5) ** 2 == n)
    return _pick(A, B, C, claims)
