"""ข้อ 13 — 1 + … + 200 = 20100 is the first triangular number above 19999, so the missing number is 101.

The answer is the missing number. ``check`` tries every n and every missing term."""

PARAMS = {'total': 19999}
ANSWER = 101
VARIANTS = [{'total': 5000}, {'total': 1000}, {'total': 300}]


def solve(total=19999):
    n = 1
    while n * (n + 1) // 2 <= total:
        n += 1
    m = n * (n + 1) // 2 - total
    return m if 1 <= m <= n else None


def check(total=19999):
    out = {m for n in range(1, 1000) for m in [n * (n + 1) // 2 - total] if 1 <= m <= n}
    return out.pop() if len(out) == 1 else None
