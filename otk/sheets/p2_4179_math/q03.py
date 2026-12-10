"""ข้อ 3 — 854 = 800 + 50 + 4 (option 3).

The answer is (hundreds value, tens value, ones value), keeping a zero place as 0. ``check`` peels the places off with divmod."""

PARAMS = {'n': 854}
ANSWER = (800, 50, 4)
VARIANTS = [{'n': 845}, {'n': 805}, {'n': 470}]


def solve(n=854):
    s = str(n).zfill(3)
    return (int(s[0]) * 100, int(s[1]) * 10, int(s[2]))


def check(n=854):
    h, r = divmod(n, 100)
    t, o = divmod(r, 10)
    return (h * 100, t * 10, o)
