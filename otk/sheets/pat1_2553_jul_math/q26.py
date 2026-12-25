"""ข้อ 26 — 53 passed something: 53 − 17 − 10 − 11 − 6 = 9 passed English and mathematics only, and 9 + 17 = 26.

``check`` adds up the regions for each possible number."""
PARAMS = {'n': 66, 'none': 13, 'three': 17, 'te': 10, 'tm': 11, 'one': 6}
ANSWER = 26
VARIANTS = [{'n': 70}, {'none': 20}, {'three': 5, 'one': 16}]


def solve(n, none, three, te, tm, one):
    return n - none - te - tm - one


def check(n, none, three, te, tm, one):
    for em in range(n + 1):                               # English and mathematics only
        if none + three + te + tm + one + em == n:
            return em + three
    return None
