"""ข้อ 29 — The digits add to 8 or 17 and 10b + a hundred fit 8: 8712 = 72 · 121.

``check`` tests all primes; m is the 72."""
PARAMS = {'m': 72}
ANSWER = 71
VARIANTS = [{'m': 47}]


def solve(m=72):
    out = [p for p in range(8000 // m * m, 9000, m) if p > 8099 and p % 10 == 2]
    out = [p // 10 % 100 for p in out if all(p // 10 % 100 % k for k in (2, 3, 5, 7))]
    return out[0] if len(out) == 1 else None


def check(m=72):
    out = [p for p in range(10, 100) if all(p % k for k in range(2, p)) and int(f'8{p}2') % m == 0]
    return out[0] if len(out) == 1 else None

