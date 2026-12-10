"""ข้อ 7 — 44 + 40 = 84 (option 3); the others make 74 and 64.

Each option is a pair (a, b). The answer is the 1-based option whose sum equals the target. ``check`` works column by column."""

PARAMS = {'opts': [(19, 55), (21, 43), (44, 40)], 'target': 84}
ANSWER = 3
VARIANTS = [{'target': 74}, {'target': 64}, {'opts': [(44, 40), (19, 55), (21, 43)]}]


def solve(opts=[(19, 55), (21, 43), (44, 40)], target=84):
    ok = [i + 1 for i, (a, b) in enumerate(opts) if a + b == target]
    return ok[0] if len(ok) == 1 else None


def check(opts=[(19, 55), (21, 43), (44, 40)], target=84):
    def f(a, b):
        out, carry, place = 0, 0, 1
        while a or b or carry:
            d = a % 10 + b % 10 + carry
            out += d % 10 * place
            carry = d // 10
            a, b, place = a // 10, b // 10, place * 10
        return out
    ok = [i + 1 for i, (a, b) in enumerate(opts) if f(a, b) == target]
    return ok[0] if len(ok) == 1 else None
