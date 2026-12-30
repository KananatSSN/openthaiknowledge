"""ข้อ 9 — 3 + 5 + 2 + 3 = 13 cm are 5200 m, and 26 minutes. The answer is the pair (metres, minutes).

``check`` adds the parts of the way; last is the last part in cm."""
PARAMS = {'last': 3}
ANSWER = (5200, 26)
VARIANTS = [{'last': 2}]


def solve(last=3):
    return (400 * (10 + last), 2 * (10 + last))


def check(last=3):
    way, t = 0, 0
    for cm in (3, 5, 2, last):
        way, t = way + cm * 400, t + cm * 400 // 200
    return (way, t)

