"""ข้อ 27 — y = 21 + kx² with 27 = k · 120², so 45 = kx² gives x² = 24000 and the distance 2x = 80√15: 80 + 15 = 95.

The number under the root is taken without square factors, although 80 and 15 have the common factor 5. ``check`` finds the
simplest form by trying all factors; h is the height 66."""
PARAMS = {'h': 66}
ANSWER = 95
VARIANTS = [{'h': 129}]


def solve(h=66):
    square = 4 * 120 * 120 * (h - 21) // 27
    a = max(k for k in range(1, 2000) if square % (k * k) == 0)
    return a + square // (a * a)


def check(h=66):
    lo, hi = 0.0, 10000.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 21 + 27 * (x / 120) ** 2 < h else (lo, x)
    n = round(4 * lo * lo)
    a, p = 1, 2
    while p * p <= n:
        while n % (p * p) == 0:
            n //= p * p
            a *= p
        p += 1
    return a + n
