"""ข้อ 5 — The mean is 120 kg.

``check`` balances around 110; j is January."""
PARAMS = {'j': 120}
ANSWER = 110
VARIANTS = [{'j': 128}]


def solve(j=120):
    return (j + 110 + 135 + 115) // 4 - 10


def check(j=120):
    return 110 + ((j - 110) + 0 + 25 + 5) / 4 - 10

