"""ข้อ 7 — The sum is the binomial expansion of (4 − 5)²⁰²⁴.

``check`` adds the terms exactly."""
PARAMS = {'n': 2024}
ANSWER = 1
VARIANTS = [{'n': 2025}]


def solve(n=2024):
    return (4 - 5) ** n


def check(n=2024):
    total, c = 0, 1
    for k in range(n + 1):
        total += c * 4 ** (n - k) * (-5) ** k
        c = c * (n - k) // (k + 1)
    return total
