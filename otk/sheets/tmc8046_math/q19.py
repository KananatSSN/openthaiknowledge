"""ข้อ 19 — 12 numbers are divisible by 4 and 6, 18, 30, 42 only by 6: 50 − 12 − 4 = 34.

``check`` lets the pupils step out; n is the 50."""
PARAMS = {'n': 50}
ANSWER = 34
VARIANTS = [{'n': 100}]


def solve(n=50):
    return n - n // 4 - n // 6 + n // 12


def check(n=50):
    row = list(range(1, n + 1))
    row = [k for k in row if k % 4]
    return len([k for k in row if k % 6])

