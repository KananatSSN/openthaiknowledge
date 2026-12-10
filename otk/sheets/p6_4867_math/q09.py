"""ข้อ 9 — 3 cm at 1 cm : 4 wa is 12 wa (option 3).

The answer is the real width. ``check`` adds per-centimetre lengths."""

PARAMS = {'cm': 3, 'per': 4}
ANSWER = 12
VARIANTS = [{'cm': 5}, {'per': 7}, {'cm': 8, 'per': 6}]


def solve(cm=3, per=4):
    return cm * per


def check(cm=3, per=4):
    return sum(per for _ in range(cm))
