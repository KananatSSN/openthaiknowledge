"""ข้อ 27 — 189 − 20 − 9.

``check`` rubs out digit by digit; d is the first digit."""
PARAMS = {'d': 3, 'n': 99}
ANSWER = 160
VARIANTS = [{'d': 3, 'n': 89}]


def solve(d=3, n=99):
    return sum(c not in ('0', str(d)) for x in range(1, n + 1) for c in str(x))


def check(d=3, n=99):
    count = 0
    for x in range(1, n + 1):
        while x:
            x, r = divmod(x, 10)
            count += r != 0 and r != d
    return count

