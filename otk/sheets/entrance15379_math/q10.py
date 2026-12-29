"""ข้อ 10 — n + 1 is a multiple of 21, so n = 20 and gcd(20, 24) = 4.

``check`` counts up to n and lists common divisors."""
PARAMS = {'p': 3, 'q': 7, 'add': 4}
ANSWER = 4
VARIANTS = [{'add': 5}, {'q': 11, 'add': 8}]


def solve(p=3, q=7, add=4):
    a, b = p * q - 1, add
    while b:
        a, b = b, a % b
    return a


def check(p=3, q=7, add=4):
    n = next(n for n in range(1, 10 ** 4) if (n - (p - 1)) % p == 0 and (n - (q - 1)) % q == 0)
    return max(d for d in range(1, n + 1) if n % d == 0 and (n + add) % d == 0)
