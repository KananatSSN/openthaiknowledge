"""ข้อ 26 — (75 + 120 + 225)/20.

``check`` averages the twenty kilograms one by one."""
PARAMS = {'kg': (5, 6, 9)}
ANSWER = 21
VARIANTS = [{'kg': (6, 6, 8)}, {'kg': (2, 2, 6)}]


def solve(kg=(5, 6, 9)):
    return sum(k * p for k, p in zip(kg, (15, 20, 25))) / sum(kg)


def check(kg=(5, 6, 9)):
    each = [15] * kg[0] + [20] * kg[1] + [25] * kg[2]
    return sum(each) / len(each)
