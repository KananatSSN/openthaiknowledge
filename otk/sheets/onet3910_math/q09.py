"""ข้อ 9 — 16000/0.8 = 20000, less 11000: 9000.

``check`` tries the prices; p is the 16000."""
PARAMS = {'p': 16000}
ANSWER = 9000
VARIANTS = [{'p': 14000}]


def solve(p=16000):
    return p * 5 // 4 - 11000


def check(p=16000):
    return next(w for w in range(0, 50000, 50) if (11000 + w) * 80 == p * 100)

