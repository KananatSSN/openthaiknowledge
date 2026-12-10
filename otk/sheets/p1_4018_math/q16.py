"""ข้อ 16 — 130 = 100 + 30 (option 2).

The answer is the tuple of nonzero place values, largest first. ``check`` peels the places off with divmod."""

PARAMS = {'n': 130}
ANSWER = (100, 30)
VARIANTS = [{'n': 103}, {'n': 145}, {'n': 110}]


def solve(n=130):
    s = str(n)
    return tuple(int(c) * 10 ** (len(s) - 1 - i) for i, c in enumerate(s) if c != '0')


def check(n=130):
    h, r = divmod(n, 100)
    t, o = divmod(r, 10)
    return tuple(x for x in (h * 100, t * 10, o) if x)
