"""ข้อ 10 — 54 + 45 = 99 and 41 + 58 = 99 (option 2); the others make 89.

Each option is a pair (a, b). The answer is the 1-based option with the same sum as the target pair. ``check`` works column by column."""

PARAMS = {'opts': [(35, 54), (41, 58), (44, 45)], 'target': (54, 45)}
ANSWER = 2
VARIANTS = [{'target': (19, 80)}, {'opts': [(35, 64), (41, 57), (44, 45)]}, {'opts': [(41, 58), (35, 54), (44, 45)]}]


def solve(opts=[(35, 54), (41, 58), (44, 45)], target=(54, 45)):
    t = sum(target)
    ok = [i + 1 for i, (a, b) in enumerate(opts) if a + b == t]
    return ok[0] if len(ok) == 1 else None


def check(opts=[(35, 54), (41, 58), (44, 45)], target=(54, 45)):
    def f(a, b):
        out, carry, place = 0, 0, 1
        while a or b or carry:
            d = a % 10 + b % 10 + carry
            out += d % 10 * place
            carry = d // 10
            a, b, place = a // 10, b // 10, place * 10
        return out
    t = f(*target)
    ok = [i + 1 for i, (a, b) in enumerate(opts) if f(a, b) == t]
    return ok[0] if len(ok) == 1 else None
