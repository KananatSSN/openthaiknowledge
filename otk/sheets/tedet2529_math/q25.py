"""ข้อ 25 — The days 6 and 42 of every 42 days.

``check`` goes through the year; n is the 365 days."""
PARAMS = {'n': 365}
ANSWER = 17
VARIANTS = [{'n': 210}]


def solve(n=365):
    return 2 * (n // 42) + (n % 42 >= 6)


def check(n=365):
    a = {d for d in range(6, n + 1, 6)}
    b = {d for s in (6, 7) for d in range(s, n + 1, 7)}
    return len(a & b)

