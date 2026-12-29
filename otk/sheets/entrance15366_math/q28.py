"""ข้อ 28 — at x = 1, g′(3)(n + 2) = 12 + 12, so n + 2 = 8.

``check`` tries n and compares slopes at x = 1."""
PARAMS = {'slope': 3, 'q': 6}
ANSWER = 6
VARIANTS = [{'slope': 2}, {'q': 9}]


def solve(slope=3, q=6):
    return (12 + 2 * q) // slope - 2


def check(slope=3, q=6):
    e = 1e-6
    right = (4 * (1 + e) ** 3 + q * (1 + e) ** 2 - 4 * (1 - e) ** 3 - q * (1 - e) ** 2) / (2 * e)
    return next(n for n in range(1, 50)
                if abs(slope * ((1 + e) ** n + 2 * (1 + e) - (1 - e) ** n - 2 * (1 - e)) / (2 * e) - right) < 1e-3)
