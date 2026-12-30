"""ข้อ 10 — 4 < a < 10.

``check`` tests the triangle inequality; m is the 7 cm."""
PARAMS = {'m': 7}
ANSWER = 5
VARIANTS = [{'m': 2}]


def solve(m=7):
    return m + 3 - abs(m - 3) - 1


def check(m=7):
    return sum(2 * max(a, 3, m) < a + 3 + m for a in range(1, 100))

