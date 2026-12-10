"""ข้อ 8 — 24 pupils pair boy-with-girl, so 12 boys and 12 girls; today two girls pair with each other, so 10 girls have boys: 10 boys came.

The answer is (total ÷ 2) − (girls left over). ``check`` pairs pupils one at a time."""

PARAMS = {'total': 24, 'girls_paired': 2}
ANSWER = 10
VARIANTS = [{'total': 30}, {'girls_paired': 4}, {'total': 18, 'girls_paired': 6}]


def solve(total=24, girls_paired=2):
    return total // 2 - girls_paired


def check(total=24, girls_paired=2):
    girls = total // 2
    boys = 0
    while girls > girls_paired:
        girls -= 1
        boys += 1
    return boys
