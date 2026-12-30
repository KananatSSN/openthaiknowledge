"""ข้อ 30 — 13 + 113, 17 + 109, …, 59 + 67.

``check`` uses a sieve; n is the 126."""
PARAMS = {'n': 126}
ANSWER = 10
VARIANTS = [{'n': 100}]


def solve(n=126):
    prime = [p for p in range(2, n) if all(p % d for d in range(2, p))]
    return sum(1 for p in prime if 2 * p <= n and n - p in prime)


def check(n=126):
    sieve = [k > 1 for k in range(n + 1)]
    for i in range(2, n):
        for k in range(2 * i, n + 1, i):
            sieve[k] = False
    return sum(sieve[k] and sieve[n - k] for k in range(n // 2 + 1))
