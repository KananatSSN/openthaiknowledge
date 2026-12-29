"""ข้อ 46 — l² + (l − 2)² = (l + 2)² gives l = 8, w = 6 and area 48.

The difference is ``d``. ``check`` searches whole lengths."""

PARAMS = {'d': 2}
ANSWER = 48
VARIANTS = [{'d': 1}, {'d': 3}, {'d': 5}]


def solve(d=2):
    return 4 * d * 3 * d                         # l² = 4ld


def check(d=2):
    return next(n * (n - d) for n in range(d + 1, 500) if n * n + (n - d) ** 2 == (n + d) ** 2)
