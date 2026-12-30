"""ข้อ 10 — 14 of 40 boys and 12 of 40 girls: 35 + 30 = 65.

``check`` counts pupil by pupil; b is the number of boys at 55 points."""
PARAMS = {'b': 8}
ANSWER = 65
VARIANTS = [{'b': 4}]


def solve(b=8):
    return (2 + 4 + b + 0 + 2 + 10) * 5 / 2


def check(b=8):
    boys = [35] * 2 + [45] * 4 + [55] * b
    boys += [65] * (40 - len(boys))
    girls = [45] * 2 + [55] * 10 + [65] * 14 + [75] * 8 + [85] * 4 + [95] * 2
    return sum(100 * sum(p < 60 for p in g) / len(g) for g in (boys, girls))

