"""ข้อ 27 — 6 + ... + 12 and 3 + ... + 11.

``check`` adds runs of neighbours; s is the 63."""
PARAMS = {'s': 63}
ANSWER = 23
VARIANTS = [{'s': 126}]


def solve(s=63):
    return s // 7 + 3 + s // 9 + 4


def check(s=63):
    return sum(next(a + n - 1 for a in range(1, 100) if sum(range(a, a + n)) == s) for n in (7, 9))

