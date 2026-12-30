"""ข้อ 4 — 5ᵃ2ᵇ = 50 = 5² · 2, so a + b = 3.

``check`` searches positive integers; N is the base 50."""
PARAMS = {'N': 50}
ANSWER = 3
VARIANTS = [{'N': 200}]


def solve(N=50):
    total = 0
    for p in (2, 5):
        while N % p == 0:
            N //= p
            total += 1
    return total


def check(N=50):
    found = [a + b for a in range(1, 12) for b in range(1, 30) if 5 ** a * 2 ** b == N]
    assert len(found) == 1
    return found[0]
