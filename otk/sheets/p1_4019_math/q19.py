"""ข้อ 19 — 71 − 9 = 62 and 66 − 4 = 62 (option 1); the others make 59 and 52.

Each option is a pair (a, b). The answer is the 1-based option with the same difference as the target pair. ``check`` works column by column."""

PARAMS = {'opts': [(66, 4), (60, 1), (65, 13)], 'target': (71, 9)}
ANSWER = 1
VARIANTS = [{'target': (61, 2)}, {'target': (60, 8)}, {'opts': [(60, 1), (66, 4), (65, 13)]}]


def solve(opts=[(66, 4), (60, 1), (65, 13)], target=(71, 9)):
    t = target[0] - target[1]
    ok = [i + 1 for i, (a, b) in enumerate(opts) if a - b == t]
    return ok[0] if len(ok) == 1 else None


def check(opts=[(66, 4), (60, 1), (65, 13)], target=(71, 9)):
    def f(a, b):
        out, borrow, place = 0, 0, 1
        while a or b:
            d = a % 10 - b % 10 - borrow
            borrow = 1 if d < 0 else 0
            out += (d + 10 * borrow) * place
            a, b, place = a // 10, b // 10, place * 10
        return out
    t = f(*target)
    ok = [i + 1 for i, (a, b) in enumerate(opts) if f(a, b) == t]
    return ok[0] if len(ok) == 1 else None
