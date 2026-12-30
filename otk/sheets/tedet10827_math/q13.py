"""ข้อ 13 — Each win makes the difference 5 larger.

``check`` moves both players; w is the 7 wins."""
PARAMS = {'w': 7}
ANSWER = 20
VARIANTS = [{'w': 8}]


def solve(w=7):
    return abs(w - 3) * (3 + 2)


def check(w=7):
    a = b = 20
    for game in 'N' * w + 'Y' * 3:
        if game == 'N':
            a, b = a + 3, b - 2
        else:
            a, b = a - 2, b + 3
    return abs(a - b)

