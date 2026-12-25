"""ข้อ 26 — n = 99k + 2 leaves k + 2 when divided by 7; k = 2 gives 4: n = 200.

4 is ``rest``. ``check`` counts up."""
PARAMS = {'rest': 4}
ANSWER = 200
VARIANTS = [{'rest': 3}, {'rest': 0}, {'rest': 6}]


def solve(rest):
    return 99 * ((rest - 2) % 7) + 2


def check(rest):
    return next(n for n in range(1, 2000) if n % 7 == rest and (n - 2) % 9 == 0 and (n - 2) % 11 == 0)
