"""ข้อ 21 — r₁ = P(1) = 1 + 2 + … + 2010 = 2021055 and r₂ = P(−1) = 1005: r₁ > r₂ and r₁ + r₂ > 0 are both true.

``check`` divides with Horner's scheme; n is the 2010."""
PARAMS = {'n': 2010}
ANSWER = 'ก, ง'
VARIANTS = [{'n': 1}]


def solve(n=2010):
    r1, r2 = n * (n + 1) // 2, n // 2 if n % 2 == 0 else -(n + 1) // 2
    return ', '.join(k for k, ok in zip('กขคง', (r1 > r2, r1 < r2, r1 == r2, r1 + r2 > 0)) if ok)


def check(n=2010):
    rest = []
    for x in (1, -1):
        v = 0
        for c in range(n, -1, -1):
            v = v * x + c
        rest.append(v)
    r1, r2 = rest
    return ', '.join(k for k, ok in zip('กขคง', (r1 > r2, r1 < r2, r1 == r2, r1 + r2 > 0)) if ok)
