"""ข้อ 8 — 2⁸ − 1 = 3 · 5 · 17, so the largest prime is 17.

``check`` tests every number; e is the exponent."""
PARAMS = {'e': 8}
ANSWER = 17
VARIANTS = [{'e': 10}]


def solve(e=8):
    n, p = 2 ** e - 1, 2
    while p * p <= n:
        if n % p == 0 and n > p:
            n //= p
        else:
            p += 1
    return n


def check(e=8):
    n = 2 ** e - 1
    return max(p for p in range(2, n + 1) if n % p == 0 and all(p % d for d in range(2, p)))

