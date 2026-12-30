"""ข้อ 26 — 15 = 2⁴ − 1, so the product telescopes to 2⁶⁴ − 1 and the number is 2⁶⁴ with the only prime 2.

``check`` multiplies out and divides by 2; add is the 1 at the end."""
PARAMS = {'factors': 4, 'add': 1}
ANSWER = 2
VARIANTS = [{'factors': 1, 'add': 0}]


def solve(factors=4, add=1):
    n = 2 ** (4 * 2 ** factors) - 1 + add
    p = 2
    while n > 1:
        if n % p == 0:
            n //= p
        else:
            p += 1
    return p


def check(factors=4, add=1):
    n = 15
    for k in range(factors):
        n *= (2 ** 2 ** k) ** 4 + 1
    n += add
    if n & (n - 1) == 0:
        return 2
    return max(p for p in range(2, n + 1) if n % p == 0 and all(p % d for d in range(2, p)))

