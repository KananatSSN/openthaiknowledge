"""ข้อ 16 — 12.34 < 123.4, 120.34 ≠ 12.34, 120.00 = 120.0, and 123.405 < 123.45 holds (option 4).

The answer is the true statement. ``check`` compares integers in thousandths."""

from fractions import Fraction

PARAMS = {'pairs': (('12.34', '>', '123.4'), ('120.34', '=', '12.34'), ('120.00', '>', '120.0'), ('123.405', '<', '123.45'))}
ANSWER = 4
VARIANTS = [{'pairs': (('12.34', '<', '123.4'), ('120.34', '=', '12.34'))}, {'pairs': (('1.5', '>', '1.45'), ('2.0', '=', '2'))}, {'pairs': (('0.3', '<', '0.25'),)}]


def solve(pairs=(('12.34', '>', '123.4'), ('120.34', '=', '12.34'), ('120.00', '>', '120.0'), ('123.405', '<', '123.45'))):
    rel = {">": lambda a, b: a > b, "<": lambda a, b: a < b, "=": lambda a, b: a == b}
    sts = [rel[op](Fraction(a), Fraction(b)) for a, op, b in pairs]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(pairs=(('12.34', '>', '123.4'), ('120.34', '=', '12.34'), ('120.00', '>', '120.0'), ('123.405', '<', '123.45'))):
    def milli(s):
        w, _, f = s.partition(".")
        return int(w) * 1000 + int((f + "000")[:3])
    rel = {">": lambda a, b: a > b, "<": lambda a, b: a < b, "=": lambda a, b: a == b}
    sts = [rel[op](milli(a), milli(b)) for a, op, b in pairs]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
