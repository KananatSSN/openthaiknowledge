"""ข้อ 3 — 731 cm = 7 m 31 cm (option 1).

The answer is (metres, centimetres). ``check`` takes 100 cm away at a time."""

PARAMS = {'cm': 731}
ANSWER = (7, 31)
VARIANTS = [{'cm': 1250}, {'cm': 99}, {'cm': 405}]


def solve(cm=731):
    return divmod(cm, 100)


def check(cm=731):
    m = 0
    while cm >= 100:
        cm -= 100
        m += 1
    return (m, cm)
