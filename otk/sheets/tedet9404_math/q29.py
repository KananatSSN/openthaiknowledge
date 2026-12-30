"""ข้อ 29 — 29, 10 · 2 and 4 · 4 claps.

``check`` says the numbers one by one; m is the last number."""
PARAMS = {'m': 100}
ANSWER = 65
VARIANTS = [{'m': 90}]


def solve(m=100):
    three, seven, both = m // 3, m // 7, m // 21
    return (three - both) + 2 * (seven - both) + 4 * both


def check(m=100):
    claps = {(False, False): 0, (True, False): 1, (False, True): 2, (True, True): 4}
    return sum(claps[k % 3 == 0, k % 7 == 0] for k in range(1, m + 1))

