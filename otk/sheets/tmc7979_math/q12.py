"""ข้อ 12 — One prime must be 2, and 18 = 5 + 13 = 7 + 11, so the smallest product is 2 · 5 · 13 = 130.

``check`` tries all triples; total is the 20."""
PARAMS = {'total': 20}
ANSWER = 130
VARIANTS = [{'total': 30}]


def prime(n):
    return n > 1 and all(n % d for d in range(2, n))


def solve(total=20):
    return min(2 * q * (total - 2 - q) for q in range(3, total // 2) if prime(q) and prime(total - 2 - q) and 2 * q < total - 2)


def check(total=20):
    primes = [n for n in range(2, total) if prime(n)]
    return min(p * q * r for p in primes for q in primes for r in primes if p < q < r and p + q + r == total)

