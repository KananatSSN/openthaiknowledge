"""ข้อ 2 — a metre and a half is 1 m 50 cm (option 2).

The distance is given in halves of a metre. The answer is (metres, centimetres). ``check`` adds 50 cm per half."""

PARAMS = {'halves': 3}
ANSWER = (1, 50)
VARIANTS = [{'halves': 5}, {'halves': 4}, {'halves': 1}]


def solve(halves=3):
    return divmod(50 * halves, 100)


def check(halves=3):
    cm = 0
    for _ in range(halves):
        cm += 50
    m = 0
    while cm >= 100:
        cm -= 100
        m += 1
    return (m, cm)
