"""ข้อ 24 — Three times her money is 930, so she had 310 and saved 217/31 = 7 a day.

``check`` saves day by day; t is the 930."""
PARAMS = {'t': 930}
ANSWER = 7
VARIANTS = [{'t': 1302}]


def solve(t=930):
    return (t // 3 - 93) // 31


def check(t=930):
    for k in range(1, 100):
        money = 93
        for _ in range(31):
            money += k
        if money + 2 * money == t:
            return k

