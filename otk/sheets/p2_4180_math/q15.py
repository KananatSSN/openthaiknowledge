"""ข้อ 15 — 658 − 616 = 42 (option 1); the others make 142 and 32.

Each option is a pair (a, b). The answer is the 1-based option whose difference is the target. ``check`` works column by column."""

PARAMS = {'opts': [(658, 616), (484, 342), (559, 527)], 'target': 42}
ANSWER = 1
VARIANTS = [{'target': 142}, {'target': 32}, {'opts': [(484, 342), (559, 527), (658, 616)]}]


def solve(opts=[(658, 616), (484, 342), (559, 527)], target=42):
    ok = [i + 1 for i, (a, b) in enumerate(opts) if a - b == target]
    return ok[0] if len(ok) == 1 else None


def check(opts=[(658, 616), (484, 342), (559, 527)], target=42):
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
