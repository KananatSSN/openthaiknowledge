"""ข้อ 1.8 — the prime ideals of Z₁₅₀ (150 = 2·3·5²) are pZ for the primes p | 150: 3.

The answer is the count. ``check`` tests each ideal dZ_n: prime iff Z_d is a domain (d > 1, no zero divisors).
"""

PARAMS = {"n": 150}
ANSWER = 3
VARIANTS = [{"n": 12}, {"n": 2025}, {"n": 210}]


def solve(n=150):
    return sum(1 for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p)))


def check(n=150):
    return sum(1 for d in range(2, n + 1) if n % d == 0 and not any(a * b % d == 0 for a in range(1, d) for b in range(1, d)))
