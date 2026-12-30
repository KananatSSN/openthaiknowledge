"""ข้อ 23 — 3,456,007 needs no sign for 10 and for 100.

``check`` builds the number from the signs; g is the lower limit."""
PARAMS = {'g': 3455999}
ANSWER = 2
VARIANTS = [{'g': 3456010}]


def solve(g=3455999):
    n = next(v for v in range(g + 1, 3459989) if v % 10 == 7)
    return str(n).count('0')


def check(g=3455999):
    n = g + 1 + (7 - g - 1) % 10
    unused = 0
    for sign in (1000000, 100000, 10000, 1000, 100, 10, 1):
        used, n = divmod(n, sign)
        assert used < 10
        unused += used == 0
    return unused

