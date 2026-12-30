"""ข้อ 9 — 358 · 2 + (356 + 1)(356 − 1) − 356².

``check`` multiplies out; n is the 356."""
PARAMS = {'n': 356}
ANSWER = 715
VARIANTS = [{'n': 256}]


def solve(n=356):
    return 2 * (n + 2) - 1


def check(n=356):
    return (n + 2) * (n + 2) - (n + 2) * n + (n + 1) * (n - 1) - n * n

