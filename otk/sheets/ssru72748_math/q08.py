"""ข้อ 8 — Z₂₀₂₄, 2024 = 2³·11·23: τ = 16 ideals dZ, of which the maximal are 2Z, 11Z, 23Z: 13 are not maximal.

The answer is the count. ``check`` tests each ideal dZ_n: maximal iff Z_n/dZ ≅ Z_d is a field (every nonzero element invertible).
"""

PARAMS = {"n": 2024}
ANSWER = 13
VARIANTS = [{"n": 12}, {"n": 30}, {"n": 2025}]


def solve(n=2024):
    divs = [d for d in range(1, n + 1) if n % d == 0]
    return len(divs) - sum(1 for d in divs if d > 1 and all(d % q for q in range(2, int(d ** 0.5) + 1)))


def check(n=2024):
    count = 0
    for d in range(1, n + 1):
        if n % d == 0:
            field = d > 1 and all(any(a * b % d == 1 for b in range(1, d)) for a in range(1, d))
            count += not field
    return count
