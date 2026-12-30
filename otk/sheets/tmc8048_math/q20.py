"""ข้อ 20 — 7 must divide n − 2: n = 2, 9, …, 93, which are 14 numbers.

``check`` tests every n; top is the 100."""
PARAMS = {'top': 100}
ANSWER = 14
VARIANTS = [{'top': 200}]


def solve(top=100):
    return (top - 1 - 2) // 7 + 1


def check(top=100):
    return sum(((n - 2) ** 2 + 7 * n) % 7 == 0 for n in range(1, top))
