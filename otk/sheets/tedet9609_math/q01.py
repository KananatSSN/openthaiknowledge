"""ข้อ 1 — 6 boxes of 2.3 kg. The answer is the option number.

``check`` adds box after box; o is in grams."""
PARAMS = {'o': [2300, 9000, 9200, 12000, 13800]}
ANSWER = 5
VARIANTS = [{'o': [9000, 9200, 12000, 13800, 2300]}]


def solve(o=[2300, 9000, 9200, 12000, 13800]):
    return o.index(6 * 2300) + 1


def check(o=[2300, 9000, 9200, 12000, 13800]):
    total = 0
    for _ in range(6):
        total += 2 * 1000 + 300
    return next(k for k, x in enumerate(o, 1) if x == total)

