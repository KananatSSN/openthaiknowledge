"""ข้อ 7 — 6350 − 3275 = 3075 cm. The answer is the pair (metres, centimetres).

``check`` takes metres and centimetres apart; w is the 3275."""
PARAMS = {'w': 3275}
ANSWER = (30, 75)
VARIANTS = [{'w': 3325}]


def solve(w=3275):
    return divmod(6350 - w, 100)


def check(w=3275):
    m, cm = 63 - w // 100, 50 - w % 100
    return (m, cm) if cm >= 0 else (m - 1, cm + 100)

