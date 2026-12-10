"""ข้อ 17 — 24 + 60 + 30 = 114 sweet, plain and green-tea drinkers, 28 more than the 86 for chocolate (option 4).

The answer is the difference. ``check`` adds the counts in turn."""

PARAMS = {'group': (24, 60, 30), 'other': 86}
ANSWER = 28
VARIANTS = [{'other': 70}, {'group': (20, 50, 40)}, {'group': (10, 15), 'other': 12}]
NOTE = 'The counts are read from the pie chart.'


def solve(group=(24, 60, 30), other=86):
    return sum(group) - other


def check(group=(24, 60, 30), other=86):
    v = -other
    for g in group:
        v += g
    return v
