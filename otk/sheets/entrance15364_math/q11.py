"""ข้อ 11 — b divides 110 and is more than 106, so b = 110 and a = 2; f(2) = 8 + 8 + 220 − 36.

``check`` tries every b and divides step by step."""
PARAMS = {'n': 216, 'r': 106, 's': 4, 'k': 36}
ANSWER = 200
VARIANTS = [{'k': 30}, {'n': 150, 'r': 40, 's': 15}]


def _gcd(p, q):
    while q:
        p, q = q, p % q
    return p


def solve(n=216, r=106, s=4, k=36):
    b = next(b for b in range(r + 1, n + 1) if (n - r) % b == 0 and b % r == s)
    a = _gcd(b, n)
    return 2 * a ** 3 + a * b - k


def check(n=216, r=106, s=4, k=36):
    (a, b), = [(max(d for d in range(1, b + 1) if b % d == 0 and n % d == 0), b)
               for b in range(1, n) if n % b == r and b % r == s]
    rest = 0
    for c in (1, a, b, -k):
        rest = rest * a + c
    return rest
