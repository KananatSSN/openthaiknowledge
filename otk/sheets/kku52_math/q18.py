"""ข้อ 18 — the same pattern: figure 6 has 5 × 12 + 6 × 13 + 2 × 8 = 154 circles.

The answer is the total. ``solve`` uses the row counts; ``check`` builds the figure.
"""

PARAMS = {"n": 6}
ANSWER = 154
VARIANTS = [{"n": 1}, {"n": 3}, {"n": 10}]


def _figure(n):
    rows = [["w"] * (2 * n) for _ in range(n - 1)]
    rows += [["b"] * (n + 1) + ["w"] * n for _ in range(n)]
    rows += [["w"] * (n + 2) for _ in range(2)]
    return rows


def solve(n=6):
    return (n - 1) * 2 * n + n * (2 * n + 1) + 2 * (n + 2)


def check(n=6):
    return sum(len(row) for row in _figure(n))
