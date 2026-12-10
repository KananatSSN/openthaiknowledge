"""ข้อ 1 — only 1/4 < 1/2 is true (option 2).

Each option is (left, sign, right). The answer is the true option. ``solve`` compares exact fractions; ``check`` cross-multiplies
integers."""

from fractions import Fraction

PARAMS = {'options': (('3/4', '<', '2/4'), ('1/4', '<', '1/2'), ('11/4', '<', '9/4'), ('5/7', '>', '6/7'))}
ANSWER = 2
VARIANTS = [{'options': (('1/4', '<', '1/2'), ('3/4', '<', '2/4'), ('11/4', '<', '9/4'), ('5/7', '>', '6/7'))}, {'options': (('3/4', '<', '2/4'), ('11/4', '<', '9/4'), ('6/7', '>', '5/7'), ('1/2', '<', '1/4'))}, {'options': (('3/4', '>', '2/4'), ('1/2', '<', '1/4'), ('11/4', '<', '9/4'), ('5/7', '>', '6/7'))}]


def solve(options=(('3/4', '<', '2/4'), ('1/4', '<', '1/2'), ('11/4', '<', '9/4'), ('5/7', '>', '6/7'))):
    def q(s):
        parts = str(s).split()
        return sum((Fraction(p) for p in parts), Fraction(0))
    ops = {"<": lambda a, b: a < b, ">": lambda a, b: a > b, "=": lambda a, b: a == b}
    hits = [k for k, (a, op, b) in enumerate(options, 1) if ops[op](q(a), q(b))]
    assert len(hits) == 1
    return hits[0]


def check(options=(('3/4', '<', '2/4'), ('1/4', '<', '1/2'), ('11/4', '<', '9/4'), ('5/7', '>', '6/7'))):
    def nd(s):
        a, b = s.split("/")
        return int(a), int(b)
    hits = []
    for k, (a, op, b) in enumerate(options, 1):
        (p, r), (s, t) = nd(a), nd(b)
        lhs, rhs = p * t, s * r
        if (op == "<" and lhs < rhs) or (op == ">" and lhs > rhs) or (op == "=" and lhs == rhs):
            hits.append(k)
    return hits[0] if len(hits) == 1 else None
