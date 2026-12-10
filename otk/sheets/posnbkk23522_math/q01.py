"""ข้อ 1 — 504 − a is a multiple of 16, so a = 8 and 2b + 3c = 31: (b, c) = (8, 5), (5, 7), (2, 9); the largest a + b + c is 21.

The answer is the maximum for a + pb + qc = T with digits 1–9. ``solve`` uses the congruence; ``check`` tries every triple."""

PARAMS = {'p': 32, 'q': 48, 'T': 504}
ANSWER = 21
VARIANTS = [{'T': 600}, {'T': 400}, {'p': 10, 'q': 20, 'T': 150}]


def solve(p=32, q=48, T=504):
    import math
    g = math.gcd(p, q)
    best = None
    for a in range(1, 10):
        if (T - a) % g:
            continue
        rest = T - a
        for c in range(1, 10):
            if (rest - q * c) % p == 0 and 1 <= (rest - q * c) // p <= 9:
                s = a + (rest - q * c) // p + c
                best = s if best is None else max(best, s)
    return best


def check(p=32, q=48, T=504):
    vals = [a + b + c for a in range(1, 10) for b in range(1, 10) for c in range(1, 10) if a + p * b + q * c == T]
    return max(vals) if vals else None
