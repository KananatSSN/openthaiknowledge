"""ข้อ 5 — 44 − 25 = 19 boys and 28 − 19 = 9 girls agree.

``check`` fills the table by trying; b is the 25."""
PARAMS = {'b': 25}
ANSWER = 9
VARIANTS = [{'b': 30}]


def solve(b=25):
    return 28 - (44 - b)


def check(b=25):
    for girls in range(37):
        boys = 80 * 35 // 100 - girls
        if boys >= 0 and boys + b == 80 * 55 // 100 and (36 - girls) + b == 80 * 65 // 100:
            return girls
    return None

