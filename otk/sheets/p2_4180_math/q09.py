"""ข้อ 9 — 573 + 172 = 745 (option 2); the others make 755 and 845.

Each option is a pair (a, b). The answer is the 1-based option whose sum is the target. ``check`` works column by column."""

PARAMS = {'opts': [(539, 216), (573, 172), (451, 394)], 'target': 745}
ANSWER = 2
VARIANTS = [{'target': 755}, {'target': 845}, {'opts': [(573, 172), (539, 216), (451, 394)]}]


def solve(opts=[(539, 216), (573, 172), (451, 394)], target=745):
    ok = [i + 1 for i, (a, b) in enumerate(opts) if a + b == target]
    return ok[0] if len(ok) == 1 else None


def check(opts=[(539, 216), (573, 172), (451, 394)], target=745):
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
