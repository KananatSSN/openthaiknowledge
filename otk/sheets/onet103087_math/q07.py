"""ข้อ 7 — 49 = 8 · 6 + 1, so the first letter A.

``check`` writes the letters; n is the 49."""
PARAMS = {'n': 49}
ANSWER = 'A'
VARIANTS = [{'n': 53}]


def solve(n=49):
    return 'ABBCCD'[(n - 1) % 6]


def check(n=49):
    s = ''
    while len(s) < n:
        s += 'ABBCCD'
    return s[n - 1]

