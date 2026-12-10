"""ข้อ 8 — the ideals of Z₂₀₂₅ (2025 = 3⁴5²) are dZ for the 15 divisors d; the prime ones are 3Z and 5Z, so 13 are not prime.

The answer is the count. ``check`` tests each ideal dZ_n by brute force: proper, and Z_n/dZ ≅ Z_d has no zero divisors.
"""

PARAMS = {"n": 2025}
ANSWER = 13
VARIANTS = [{"n": 12}, {"n": 30}, {"n": 49}]


def solve(n=2025):
    divs = [d for d in range(1, n + 1) if n % d == 0]
    primes = [d for d in divs if d > 1 and all(d % q for q in range(2, d))]
    return len(divs) - len(primes)


def check(n=2025):
    count = 0
    for d in range(1, n + 1):
        if n % d:
            continue
        prime = d > 1 and not any(a * b % d == 0 for a in range(1, d) for b in range(1, d))
        count += not prime
    return count
