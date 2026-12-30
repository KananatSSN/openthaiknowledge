"""ข้อ 27 — Backwards from 29: 58; then 116 and 49; then 232, 107 and 98: 232 + 107 + 98 = 437.

``check`` runs the function on every number; v is the 29."""
PARAMS = {'v': 29}
ANSWER = 437
VARIANTS = [{'v': 24}]


def solve(v=29):
    level = {v}
    for _ in range(3):
        level = {2 * n for n in level} | {n - 9 for n in level if n > 9 and n % 2 == 0}
    return sum(level)


def check(v=29):
    total = 0
    for m in range(1, 1000):
        n = m
        for _ in range(3):
            n = n // 2 if n % 2 == 0 else n + 9
        total += m if n == v else 0
    return total
