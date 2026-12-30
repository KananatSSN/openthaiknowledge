"""ข้อ 7 — 8c + 5(c − 9) ≤ 200 gives c ≤ 18.8.

``check`` tries the numbers; s is the 200."""
PARAMS = {'s': 200}
ANSWER = 18
VARIANTS = [{'s': 250}]


def solve(s=200):
    return (s + 45) // 13


def check(s=200):
    return max(c for c in range(10, 100) if 8 * c + 5 * (c - 9) <= s)

