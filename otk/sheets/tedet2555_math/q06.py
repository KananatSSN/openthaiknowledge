"""ข้อ 6 — 50,000 − 100 − 400. The answer is the option number.

``check`` follows the money; o lists the options in hundreds."""
PARAMS = {'o': (375, 475, 495, 530, 595)}
ANSWER = 3
VARIANTS = [{'o': (495, 475, 375, 530, 595)}]


def solve(o=(375, 475, 495, 530, 595)):
    return o.index((50000 - 2500 * 20 // 100) // 100) + 1


def check(o=(375, 475, 495, 530, 595)):
    cheat = 0
    for paid, back in ((500, True), (2000, True), (50000, False)):
        cheat += paid
        if back:
            cheat -= paid + paid // 5
    return next(k for k, v in enumerate(o, 1) if 100 * v == cheat)

