"""ข้อ 7 — 1.3 + 0.9 + 2.2 + 1.9 = 6.3 kg.

``check`` counts the marks of the bars; b lists the bars in tenths."""
PARAMS = {'b': (13, 9, 22, 19)}
ANSWER = 630
VARIANTS = [{'b': (13, 9, 22, 18)}]


def solve(b=(13, 9, 22, 19)):
    return sum(b) * 10


def check(b=(13, 9, 22, 19)):
    marks = sum(sum(m < x for x in b) for m in range(30))
    return marks * 100 // 10

