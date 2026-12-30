"""ข้อ 9 — 8 and 2p for the 14 odd primes up to 50.

``check`` uses the shape of such numbers; m is the bound."""
PARAMS = {'m': 100}
ANSWER = 15
VARIANTS = [{'m': 80}]


def solve(m=100):
    return sum(sum(n % d == 0 for d in range(1, n + 1)) == 4 for n in range(2, m + 1, 2))


def check(m=100):
    odd = [p for p in range(3, m // 2 + 1) if all(p % d for d in range(2, p))]
    return len(odd) + (m >= 8)

