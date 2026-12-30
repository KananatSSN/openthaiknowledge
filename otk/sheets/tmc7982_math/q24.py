"""ข้อ 24 — P is a product of two x² − 2px + p² + q² with q ≠ 0: constants 5 · 5 from 4 factors (10 products) and 1 · 25 from 1 and
5 factors (5 products), 15 in all.

None of the options 48, 30, 26, 20, 16 is 15 (nor 11, the number with four different roots). ``check`` searches the
coefficients; k is the constant term."""
PARAMS = {'k': 25}
ANSWER = 15
VARIANTS = [{'k': 10}]


def solve(k=25):
    def factors(n):
        return sum(p * p + q * q == n for p in range(-n, n + 1) for q in range(1, n + 1))
    total = 0
    for d in range(1, k + 1):
        if k % d == 0 and d * d <= k:
            m = factors(d)
            total += m * (m + 1) // 2 if d * d == k else m * factors(k // d)
    return total


def check(k=25):
    # every root divides k, so it is one of finitely many Gaussian numbers; collect products of conjugate pairs
    roots = [(p, q) for p in range(-k, k + 1) for q in range(1, k + 1) if k % (p * p + q * q) == 0]
    found = set()
    for p, q in roots:
        for r, s in roots:
            u, v, w, z = -2 * p, p * p + q * q, -2 * r, r * r + s * s
            if v * z == k:
                found.add((u + w, v + z + u * w, u * z + v * w))
    return len(found)
