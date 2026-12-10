"""ข้อ 4 — 303 = 300 + 0 + 3 (option 1).

The answer is (hundreds value, tens value, ones value), keeping a zero place as 0. ``check`` peels the places off with divmod."""

PARAMS = {'n': 303}
ANSWER = (300, 0, 3)
VARIANTS = [{'n': 330}, {'n': 313}, {'n': 909}]


def solve(n=303):
    s = str(n).zfill(3)
    return (int(s[0]) * 100, int(s[1]) * 10, int(s[2]))


def check(n=303):
    h, r = divmod(n, 100)
    t, o = divmod(r, 10)
    return (h * 100, t * 10, o)
