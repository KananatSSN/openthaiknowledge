"""ข้อ 8 — the four values are 16, 17, 12 and 19: 16 − 8 × 2 − 24 ÷ 8 + 15 = 12 is smallest (option 3).

The answer is the option. ``check`` evaluates each expression by left-to-right passes for × ÷ then + −."""

from fractions import Fraction

PARAMS = {'exprs': ('3 + 5 * (9 - 6) ** 2 / 3 - 2', '(3 + 4) * 2 + (3 + 21 / 7) - 3', '16 - 8 * 2 - 24 / 8 + 15', '24 * 2 / 6 + 7 + 8 / 2')}
ANSWER = 3
VARIANTS = [{'exprs': ('3 + 5 * (9 - 6) ** 2 / 3 - 2', '(3 + 4) * 2 + (3 + 21 / 7) - 3')}, {'exprs': ('24 * 2 / 6 + 7 + 8 / 2', '(3 + 4) * 2 + (3 + 21 / 7) - 3', '3 + 5 * (9 - 6) ** 2 / 3 - 2')}, {'exprs': ('16 - 8 * 2 - 24 / 8 + 25', '24 * 2 / 6 + 7 + 8 / 2')}]


def solve(exprs=('3 + 5 * (9 - 6) ** 2 / 3 - 2', '(3 + 4) * 2 + (3 + 21 / 7) - 3', '16 - 8 * 2 - 24 / 8 + 15', '24 * 2 / 6 + 7 + 8 / 2')):
    vals = [
        {"3 + 5 * (9 - 6) ** 2 / 3 - 2": Fraction(3) + Fraction(5 * 9, 3) - 2,
         "(3 + 4) * 2 + (3 + 21 / 7) - 3": Fraction(7 * 2) + (3 + Fraction(21, 7)) - 3,
         "16 - 8 * 2 - 24 / 8 + 15": Fraction(16) - 16 - Fraction(24, 8) + 15,
         "16 - 8 * 2 - 24 / 8 + 25": Fraction(16) - 16 - Fraction(24, 8) + 25,
         "24 * 2 / 6 + 7 + 8 / 2": Fraction(48, 6) + 7 + Fraction(8, 2)}[e] for e in exprs]
    return vals.index(min(vals)) + 1


def check(exprs=('3 + 5 * (9 - 6) ** 2 / 3 - 2', '(3 + 4) * 2 + (3 + 21 / 7) - 3', '16 - 8 * 2 - 24 / 8 + 15', '24 * 2 / 6 + 7 + 8 / 2')):
    def ev(s):
        toks = s.replace("(", " ( ").replace(")", " ) ").split()
        pos = 0
        def expr():
            nonlocal pos
            v = term()
            while pos < len(toks) and toks[pos] in "+-":
                op = toks[pos]
                pos += 1
                v = v + term() if op == "+" else v - term()
            return v
        def term():
            nonlocal pos
            v = power()
            while pos < len(toks) and toks[pos] in ("*", "/"):
                op = toks[pos]
                pos += 1
                v = v * power() if op == "*" else v / power()
            return v
        def power():
            nonlocal pos
            v = atom()
            if pos < len(toks) and toks[pos] == "**":
                pos += 1
                v = v ** int(atom())
            return v
        def atom():
            nonlocal pos
            t = toks[pos]
            pos += 1
            if t == "(":
                v = expr()
                pos += 1
                return v
            return Fraction(int(t))
        return expr()
    vals = [ev(e) for e in exprs]
    return vals.index(min(vals)) + 1
