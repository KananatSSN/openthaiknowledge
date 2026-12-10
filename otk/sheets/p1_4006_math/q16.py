"""ข้อ 16 — 100 = 100 + 0 + 0 in expanded form (hundreds + tens + ones) (option 2).

The answer is (hundreds value, tens value, ones value). ``check`` peels the places off with divmod."""

PARAMS = {'n': 100}
ANSWER = (100, 0, 0)
VARIANTS = [{'n': 110}, {'n': 101}, {'n': 99}]


def solve(n=100):
    s = str(n).zfill(3)
    return (int(s[0]) * 100, int(s[1]) * 10, int(s[2]))


def check(n=100):
    h, r = divmod(n, 100)
    t, o = divmod(r, 10)
    return (h * 100, t * 10, o)
