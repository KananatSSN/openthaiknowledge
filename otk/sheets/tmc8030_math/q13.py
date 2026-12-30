"""ข้อ 13 — 10p < 2024 − p gives p ≤ 183, so the difference is at least 2024 − 366 = 1658.

``check`` tests all scores; n is the 2024."""
PARAMS = {'n': 2024}
ANSWER = 1658
VARIANTS = [{'n': 2025}]


def solve(n=2024):
    return n - 2 * ((n - 1) // 11)


def check(n=2024):
    return min(n - p - p for p in range(n + 1) if 10 * p < n - p)
