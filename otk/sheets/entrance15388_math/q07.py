"""ข้อ 7 — 2i/(1 + i) = 1 + i, and (1 + i)¹² = (2i)⁶ = −64.

``check`` multiplies it out."""
PARAMS = {'n': 12}
ANSWER = -64
VARIANTS = [{'n': 8}, {'n': 4}]


def solve(n=12):
    return 2 ** (n // 2) * {0: 1, 2: 0, 4: -1, 6: 0}[n % 8]


def check(n=12):
    z, p = 2j / (1 + 1j), 1
    for _ in range(n):
        p *= z
    return p.real
