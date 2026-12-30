"""ข้อ 21 — The n-th figure has n + n² + (n + n²) + 2n² + 3n + 4n = 4n² + 9n cubes.

``check`` extends the six columns by their differences; n is the number 12."""
PARAMS = {'n': 12}
ANSWER = 684
VARIANTS = [{'n': 10}]


def solve(n=12):
    return 4 * n * n + 9 * n


def check(n=12):
    cells = ((1, 2, 3, 4), (1, 4, 9, 16), (2, 6, 12, 20), (2, 8, 18, 32), (3, 6, 9, 12), (4, 8, 12, 16))
    total = 0
    for a, b, c, d in cells:
        assert d - c - (c - b) == c - b - (b - a)
        second = c - 2 * b + a
        total += a + (n - 1) * (b - a) + (n - 1) * (n - 2) // 2 * second
    return total

