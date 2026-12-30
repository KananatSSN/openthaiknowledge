"""ข้อ 13 — 18 bags of 49 baht.

``check`` compares the takings; m lists the bags sold from January to June."""
PARAMS = {'m': [32, 38, 26, 34, 44, 40]}
ANSWER = 882
VARIANTS = [{'m': [32, 38, 28, 34, 44, 40]}]


def solve(m=[32, 38, 26, 34, 44, 40]):
    return (max(m) - min(m)) * 49


def check(m=[32, 38, 26, 34, 44, 40]):
    money = sorted(49 * k for k in m)
    return money[-1] - money[0]

