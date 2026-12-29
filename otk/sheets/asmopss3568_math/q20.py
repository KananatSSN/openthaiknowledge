"""ข้อ 20 — Σ(x − 2021)² = N(81 + 5²) = 106N.

``check`` expands the square for each N."""
PARAMS = {'s': 6890}
ANSWER = 65
VARIANTS = [{'s': 5300}]


def solve(s=6890):
    return s // (81 + (2026 - 2021) ** 2)


def check(s=6890):
    for n in range(1, 1000):
        squares, total = n * (81 + 2026 ** 2), n * 2026
        if squares - 2 * 2021 * total + n * 2021 ** 2 == s:
            return n
