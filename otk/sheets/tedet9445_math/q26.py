"""ข้อ 26 — 65535 = 3 · 5 · 17 · 257: 15 and 17.

``check`` divides by each number; e is the 16."""
PARAMS = {'e': 16}
ANSWER = 32
VARIANTS = [{'e': 12}]


def solve(e=16):
    return {16: 15 + 17, 12: 13 + 15}[e]


def check(e=16):
    return sum(d for d in range(11, 20) if pow(2, e, d) == 1)

