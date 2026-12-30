"""ข้อ 9 — 8383 = 83 · 101, and 89 and 97 are the primes between them.

``check`` tries all factors; n is the 8383."""
PARAMS = {'n': 8383}
ANSWER = 2
VARIANTS = [{'n': 7387}]


def prime(n):
    return n > 1 and all(n % d for d in range(2, n))


def solve(n=8383):
    m = next(d for d in range(2, n) if n % d == 0)
    return sum(prime(p) for p in range(m + 1, n // m))


def check(n=8383):
    counts = set()
    for m in range(2, n):
        if n % m == 0 and m < n // m:
            counts.add(len([p for p in range(m + 1, n // m) if pow(2, p - 1, p) == 1 and prime(p)]))
    return counts.pop() if len(counts) == 1 else None

