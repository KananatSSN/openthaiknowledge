"""ข้อ 29 — 2⁸¹ + 2⁶⁴ = 2⁶⁴(2¹⁷ + 1) = 2⁶⁴ · 3 · 43691, so p = 43691.

``check`` tests every five-digit prime; e is the exponent 3⁴."""
PARAMS = {'e': 81}
ANSWER = 43691
VARIANTS = [{'e': 78}]


def solve(e=81):
    # largest prime factor of 2^(e − 64) + 1 with five digits, 0 when there is none
    n, p, found = 2 ** (e - 64) + 1, 2, 0
    while n > 1:
        if n % p == 0:
            n //= p
            found = p
        else:
            p += 1
    return found if found > 9999 else 0


def check(e=81):
    n = (1 << e) + (1 << 64)
    good = [p for p in range(10001, 100000, 2) if n % p == 0 and all(p % d for d in range(3, int(p ** 0.5) + 1, 2))]
    return max(good) if good else 0
