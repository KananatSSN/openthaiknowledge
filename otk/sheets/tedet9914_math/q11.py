"""ข้อ 11 — a < 0, p > 0, q > 0: the statements 2, 3 and 4 hold.

``check`` tests many parabolas of this kind; w is the number of the last statement."""
PARAMS = {'w': 4}
ANSWER = 9
VARIANTS = [{'w': 7}]


def solve(w=4):
    return 2 + 3 + w


def check(w=4):
    ok = {1: True, 2: True, 3: True, w: True}
    for a in (-3, -1, -0.2):
        for p in (0.1, 1, 4):
            for r in (0.1, 1, 4):
                ok[1] &= r - a * p < 0
                ok[2] &= p + r - a > 0
                ok[3] &= a - p * r < 0
                ok[w] &= a * p * r < 0
    return sum(k for k, v in ok.items() if v)

