"""ข้อ 20 — 10a + b = a + b + ab gives b = 9; the primes are 19, 29, 59, 79, 89: five.

``check`` tests all two-digit primes; m is a factor put before the product P(n)."""
PARAMS = {'m': 1}
ANSWER = 5
VARIANTS = [{'m': 3}]


def solve(m=1):
    # 9a = m·a·b
    b = 9 // m
    return sum(all((10 * a + b) % d for d in (2, 3, 5, 7)) for a in range(1, 10))


def check(m=1):
    primes = [n for n in range(10, 100) if all(n % d for d in range(2, n))]
    return sum(n == sum(map(int, str(n))) + m * int(str(n)[0]) * int(str(n)[1]) for n in primes)
