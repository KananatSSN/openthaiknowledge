"""ข้อ 21 — Term 40 is 3 + 1 = 4, and so is every term with an even place: 20 of them.

``check`` lists the terms."""
PARAMS = {'count': 40, 'like': 40}
ANSWER = 20
VARIANTS = [{'count': 41, 'like': 41}, {'count': 30, 'like': 7}]


def solve(count=40, like=40):
    return count // 2 if like % 2 == 0 else (count + 1) // 2


def check(count=40, like=40):
    terms = [3 + (-1) ** n for n in range(1, max(count, like) + 1)]
    return terms[:count].count(terms[like - 1])
