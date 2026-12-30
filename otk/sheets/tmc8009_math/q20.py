"""ข้อ 20 — The product ends in 0, so 2 and 5 are among the primes; the others have the sum 36 and a product ending in 3: 7 · 29 or 17 · 19, and
17² + 19² = 650 is smaller.

``check`` lists all sets of four primes; s is the 43."""
from itertools import combinations

PARAMS = {'s': 43}
ANSWER = 650
VARIANTS = [{'s': 33}]


def prime(n):
    return n > 1 and all(n % d for d in range(2, n))


def solve(s=43):
    rest = s - 7
    found = [(a, rest - a) for a in range(3, rest // 2 + 1) if a != 5 and 2 * a != rest and prime(a) and prime(rest - a) and a * (rest - a) % 10 == 3]
    return min(a * a + b * b if a > 5 else 25 + b * b for a, b in found)


def check(s=43):
    primes = [p for p in range(2, s) if prime(p)]
    return min(m * m + c * c for i, t, m, c in combinations(primes, 4) if i + t + m + c == s and i * t * m * c % 100 == 30)

