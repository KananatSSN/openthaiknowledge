"""ข้อ 18 — 1771.17 − 1336.19 = 434.98.

``check`` computes with whole hundredths; w is the 74 kg."""
PARAMS = {'w': 74}
ANSWER = 434
VARIANTS = [{'w': 70}]


def solve(w=74):
    man = 66.47 + 55 / 4 * w + 5 * 178 - 6.76 * 30
    woman = 655.1 + 9.56 * 54 + 37 / 20 * 165 - 4.68 * 30
    return int(man - woman)


def check(w=74):
    man = 6647 + 1375 * w + 500 * 178 - 676 * 30
    woman = 65510 + 956 * 54 + 185 * 165 - 468 * 30
    return (man - woman) // 100

