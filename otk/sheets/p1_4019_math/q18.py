"""ข้อ 18 — 47 − 24 = 23 (option 1); the others make 3 and 13.

Each option is a pair (a, b). The answer is the 1-based option whose difference equals the target. ``check`` works column by column."""

PARAMS = {'opts': [(47, 24), (52, 49), (65, 52)], 'target': 23}
ANSWER = 1
VARIANTS = [{'target': 3}, {'target': 13}, {'opts': [(52, 49), (65, 52), (47, 24)]}]


def solve(opts=[(47, 24), (52, 49), (65, 52)], target=23):
    ok = [i + 1 for i, (a, b) in enumerate(opts) if a - b == target]
    return ok[0] if len(ok) == 1 else None


def check(opts=[(47, 24), (52, 49), (65, 52)], target=23):
    def f(a, b):
        out, borrow, place = 0, 0, 1
        while a or b:
            d = a % 10 - b % 10 - borrow
            borrow = 1 if d < 0 else 0
            out += (d + 10 * borrow) * place
            a, b, place = a // 10, b // 10, place * 10
        return out
    ok = [i + 1 for i, (a, b) in enumerate(opts) if f(a, b) == target]
    return ok[0] if len(ok) == 1 else None
