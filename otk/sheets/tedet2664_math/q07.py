"""ข้อ 7 — The corridor, the way to the classroom and the way round the field.

``check`` compares usual lengths in centimetres with one metre; o lists them."""
PARAMS = {'o': (2000, 15, 5000, 4, 20, 40000)}
ANSWER = 3
VARIANTS = [{'o': (2000, 15, 5000, 4, 300, 40000)}]


def solve(o=(2000, 15, 5000, 4, 20, 40000)):
    return sum(v >= 100 for v in o)


def check(o=(2000, 15, 5000, 4, 20, 40000)):
    return len(o) - len([v for v in o if v // 100 == 0])

