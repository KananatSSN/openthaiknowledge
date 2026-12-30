"""ข้อ 25 — 84.9 kg: three bags of 21 kg and one of 21.9 kg.

``check`` tries the price steps of the four bags; w lists the masses in tenths of a kilogram."""
from itertools import combinations_with_replacement

PARAMS = {'w': (221, 210, 185, 233)}
ANSWER = 545
VARIANTS = [{'w': (221, 210, 185, 223)}]


PRICE = (0, 100, 245, 478, 690, 800)      # up to 20, 21, 22, 23, 24 and 25 kg


def solve(w=(221, 210, 185, 233)):
    total = sum(w)
    best = {0: 0}
    for _ in w:
        new = {}
        for t, v in best.items():
            for x in range(150, 251):
                if t + x <= total:
                    pay = v + PRICE[max(0, -(-(x - 200) // 10))]
                    if pay < new.get(t + x, 10 ** 6):
                        new[t + x] = pay
        best = new
    return best[total]


def check(w=(221, 210, 185, 233)):
    return min(sum(PRICE[k] for k in s) for s in combinations_with_replacement(range(6), 4) if sum(200 + 10 * k for k in s) >= sum(w))

