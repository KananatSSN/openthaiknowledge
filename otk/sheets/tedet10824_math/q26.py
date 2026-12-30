"""ข้อ 26 — The sum ends in 0 unless 4 divides n.

``check`` computes the powers; m is the lower bound 10."""
PARAMS = {'m': 10}
ANSWER = 12
VARIANTS = [{'m': 21}]


def solve(m=10):
    return -(-m // 4) * 4


def check(m=10):
    return next(n for n in range(m, 100) if (331 ** n + 332 ** n + 333 ** n + 334 ** n) % 10)

