"""ข้อ 19 — 17 lorries carry only 85,000 kg.

``check`` loads lorry by lorry; m is the mass in kilograms."""
PARAMS = {'m': 87600}
ANSWER = 18
VARIANTS = [{'m': 92600}]


def solve(m=87600):
    return -(-m // 5000)


def check(m=87600):
    lorries = 0
    while m > 0:
        m -= 5000
        lorries += 1
    return lorries

