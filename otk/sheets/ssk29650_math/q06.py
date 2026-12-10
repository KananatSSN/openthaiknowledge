"""ข้อ 1.6 — □ = 71,640 + 157,062 − 102,965 = 125,737.

The answer is □. ``check`` tries the options."""

PARAMS = {'a': 102965, 'b': 157062, 'c': 71640}
ANSWER = 125737
VARIANTS = [{'c': 80000}, {'a': 100000}, {'b': 200000}]


def solve(a=102965, b=157062, c=71640):
    return c + b - a


def check(a=102965, b=157062, c=71640):
    lo, hi = 0, 10 ** 7
    while lo < hi:
        m = (lo + hi) // 2
        if a + m - b < c:
            lo = m + 1
        else:
            hi = m
    return lo
