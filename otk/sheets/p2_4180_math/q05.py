"""ข้อ 5 — 524 + 101 = 625 (option 3); the others make 635 and 725.

Each option is a pair (a, b). The answer is the 1-based option whose sum is the target. ``check`` works column by column."""

PARAMS = {'opts': [(421, 214), (112, 613), (524, 101)], 'target': 625}
ANSWER = 3
VARIANTS = [{'target': 635}, {'target': 725}, {'opts': [(524, 101), (112, 613), (421, 214)]}]


def solve(opts=[(421, 214), (112, 613), (524, 101)], target=625):
    ok = [i + 1 for i, (a, b) in enumerate(opts) if a + b == target]
    return ok[0] if len(ok) == 1 else None


def check(opts=[(421, 214), (112, 613), (524, 101)], target=625):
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
