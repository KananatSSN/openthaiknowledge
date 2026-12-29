"""ข้อ 34 — the total falls by 9 and the mean by 0.09, so there are 100 numbers.

``check`` tries each size."""
PARAMS = {'wrong': 10, 'right': 1, 'before': 9, 'after': 8.91}
ANSWER = 100
VARIANTS = [{'after': 8.82}, {'right': 4, 'after': 8.96}]


def solve(wrong=10, right=1, before=9, after=8.91):
    return round((wrong - right) / (before - after))


def check(wrong=10, right=1, before=9, after=8.91):
    (n,) = [n for n in range(1, 1001) if abs((n * before - wrong + right) / n - after) < 1e-9]
    return n
