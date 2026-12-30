"""ข้อ 6 — Tom is 20 g away.

``check`` looks outwards from 1,000 g; w lists the guesses in grams."""
PARAMS = {'w': (1100, 970, 1020, 890, 1500)}
ANSWER = 20
VARIANTS = [{'w': (1100, 970, 1040, 890, 1500)}]


def solve(w=(1100, 970, 1020, 890, 1500)):
    return min(abs(x - 1000) for x in w)


def check(w=(1100, 970, 1020, 890, 1500)):
    d = 0
    while 1000 - d not in w and 1000 + d not in w:
        d += 1
    return d

