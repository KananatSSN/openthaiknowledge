"""ข้อ 13 — 69 + 40 + 50.

``check`` fills the baskets one by one; m lists the last three years."""
PARAMS = {'m': (419, 243, 302)}
ANSWER = 159
VARIANTS = [{'m': (419, 249, 302)}]


def solve(m=(419, 243, 302)):
    return sum(v // 6 for v in m)


def check(m=(419, 243, 302)):
    baskets = 0
    for v in m:
        while v >= 6:
            v -= 6
            baskets += 1
    return baskets

