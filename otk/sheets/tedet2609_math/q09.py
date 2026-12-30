"""ข้อ 9 — 5 · 120 = 600 cm.

``check`` joins piece by piece; n is the 5 pieces."""
PARAMS = {'n': 5}
ANSWER = 6
VARIANTS = [{'n': 10}]


def solve(n=5):
    return n * 120 // 100


def check(n=5):
    cm = 0
    for _ in range(n):
        cm += 100 + 20
    return cm // 100 if cm % 100 == 0 else None

