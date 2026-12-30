"""ข้อ 12 — 5 kg cost 80, 10 kg cost 100 (the closed point) and 15 kg cost 120 + 40 = 160: 340.

``check`` adds the steps of the graph; w is the 15."""
PARAMS = {'w': 15}
ANSWER = 340
VARIANTS = [{'w': 20}]


def solve(w=15):
    def fee(x):
        return 60 + 4 * x if x <= 10 else 120 + 8 * (x - 10)
    return fee(5) + fee(10) + fee(w)


def check(w=15):
    total = 0
    for x in (5, 10, w):
        (x0, y0), (x1, y1) = ((0, 60), (10, 100)) if x <= 10 else ((10, 120), (30, 280))
        total += y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return total

