"""ข้อ 27 — (17 + 21 + 19 + 3·23)/6 = 126/6.

``check`` averages the list with 23 written three times."""
PARAMS = {'w': 3}
ANSWER = 21
VARIANTS = [{'w': 1}]


def solve(w=3):
    return (17 + 21 + 19 + w * 23) / (3 + w)


def check(w=3):
    data = [17, 21, 19] + [23] * w
    return sum(data) / len(data)
