"""ข้อ 2 — 107, 117 and 127.

``check`` tests every digit; h is the 135 cm."""
PARAMS = {'h': 135}
ANSWER = 3
VARIANTS = [{'h': 165}]


def solve(h=135):
    return sum(107 + 10 * d < h for d in range(10))


def check(h=135):
    return len([v for v in range(100, h) if str(v)[2] == '7'])

