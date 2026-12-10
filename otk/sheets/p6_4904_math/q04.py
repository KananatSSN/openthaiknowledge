"""ข้อ 4 — 6 questions for 14 marks: 6 : 14 (option 3).

The answer is (questions, marks). ``check`` keeps the given order."""

PARAMS = {'q': 6, 'm': 14}
ANSWER = (6, 14)
VARIANTS = [{'q': 10}, {'m': 20}, {'q': 3, 'm': 9}]


def solve(q=6, m=14):
    return (q, m)


def check(q=6, m=14):
    return tuple([q, m])
