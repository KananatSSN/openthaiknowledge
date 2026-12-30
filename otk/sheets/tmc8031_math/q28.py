"""ข้อ 28 — f = x + 543 is the only choice (2 · 2025 > 2568), and g = x + 544 is the least: g(2568) = 3112.

``check`` tries the coefficients; s is the 2568 of f(2025) = s."""
PARAMS = {'s': 2568}
ANSWER = 3112
VARIANTS = [{'s': 3000}]


def solve(s=2568):
    return 2568 + s - 2025 + 1


def check(s=2568):
    values = []
    for a in range(1, 5):
        b = s - 2025 * a
        if b > 0:
            # f < g for all x forces the same slope
            values.append(min(a * 2568 + c for c in range(1, s + 2) if c > b))
    return min(values)
