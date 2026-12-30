"""ข้อ 11 — 3,800 − 3,100.

``check`` counts the marks between the hands; j and a are the marks after 3 kg and before 4 kg."""
PARAMS = {'j': 1, 'a': 2}
ANSWER = 700
VARIANTS = [{'j': 3, 'a': 1}]


def solve(j=1, a=2):
    return (4000 - 100 * a) - (3000 + 100 * j)


def check(j=1, a=2):
    marks = list(range(0, 10001, 100))
    return 100 * (marks.index(4000) - a - marks.index(3000) - j)

