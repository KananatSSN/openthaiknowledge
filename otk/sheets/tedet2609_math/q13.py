"""ข้อ 13 — 29 + 38.

``check`` tests each number; b is the 40."""
PARAMS = {'b': 40}
ANSWER = 67
VARIANTS = [{'b': 70}]


def solve(b=40):
    return sum(v for v in (26, 53, 29, 18, 38, 65, 11, 74) if v < b and v // 10 + v % 10 == 11)


def check(b=40):
    eleven = {10 * a + 11 - a for a in range(2, 10)}
    return sum(eleven & {26, 53, 29, 18, 38, 65, 11, 74} & set(range(b)))

