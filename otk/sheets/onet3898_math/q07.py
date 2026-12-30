"""ข้อ 7 — 1.6 + 0.5 = 2.1 m. The answer is the pair (metres, centimetres).

``check`` adds metres and centimetres apart; c is the 50."""
PARAMS = {'c': 50}
ANSWER = (2, 10)
VARIANTS = [{'c': 65}]


def solve(c=50):
    return divmod(160 + c, 100)


def check(c=50):
    m, cm = 1, 60 + c
    while cm >= 100:
        m, cm = m + 1, cm - 100
    return (m, cm)

