"""ข้อ 3 — 900 numbers less the 8·9·9 with no digit in its own place: 252.

``check`` goes through the numbers."""
PARAMS = {'n': 3}
ANSWER = 252
VARIANTS = [{'n': 2}]


def solve(n=3):
    return 9 * 10 ** (n - 1) - 8 * 9 ** (n - 1)


def check(n=3):
    return sum(any(int(d) == i for i, d in enumerate(str(k), 1)) for k in range(10 ** (n - 1), 10 ** n))
