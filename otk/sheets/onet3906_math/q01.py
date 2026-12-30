"""ข้อ 1 — 184950 + 70000 = 254950.

``check`` adds thirty-five times; b is the 15050."""
PARAMS = {'b': 15050}
ANSWER = 254950
VARIANTS = [{'b': 25050}]


def solve(b=15050):
    return 200000 - b + 70000


def check(b=15050):
    s = 200000 - b
    for _ in range(35):
        s += 2000
    return s

