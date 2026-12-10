"""ข้อ 1.2 — 18,599 + 32,653 = 51,252 and 94,656 − 48,421 = 46,235: 5017 apart.

The answer is the difference. ``check`` adds digit columns by hand."""

PARAMS = {'a': (18599, 32653), 'b': (94656, 48421)}
ANSWER = 5017
VARIANTS = [{'a': (18599, 42653)}, {'b': (94656, 38421)}, {'a': (10000, 20000)}]


def solve(a=(18599, 32653), b=(94656, 48421)):
    return abs(sum(a) - (b[0] - b[1]))


def check(a=(18599, 32653), b=(94656, 48421)):
    def add(x, y):
        out, carry, p = 0, 0, 1
        while x or y or carry:
            s = x % 10 + y % 10 + carry
            out += (s % 10) * p
            carry = s // 10
            x, y, p = x // 10, y // 10, p * 10
        return out
    s1 = add(*a)
    s2 = b[0] - b[1]
    return s1 - s2 if s1 > s2 else s2 - s1
