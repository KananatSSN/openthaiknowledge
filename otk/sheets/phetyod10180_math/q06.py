"""ข้อ 6 — The kth term is k · 9(2k + 1), so the sum is 9(2 · 2870 + 210) = 53550.

``check`` adds the terms as printed."""
PARAMS = {'n': 20}
ANSWER = 53550
VARIANTS = [{'n': 10}]


def solve(n=20):
    return 9 * (n * (n + 1) * (2 * n + 1) // 3 + n * (n + 1) // 2)


def check(n=20):
    return sum(k * ((3 * k + 3) ** 2 - (3 * k) ** 2) for k in range(1, n + 1))
