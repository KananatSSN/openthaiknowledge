"""ข้อ 29 — 9 · 9 numbers from 0 to 99, without 0 but with 100.

``check`` writes the numbers; d is the digit 7."""
PARAMS = {'d': 7}
ANSWER = 81
VARIANTS = [{'d': 1}]


def solve(d=7):
    return 9 * 9 - 1 + (d not in (0, 1))


def check(d=7):
    return sum(str(d) not in str(v) for v in range(1, 101))

