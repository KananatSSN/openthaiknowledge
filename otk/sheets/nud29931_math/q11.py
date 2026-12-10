"""ข้อ 11 — 0.3343434… (34 repeating after the 3) = (334 − 3)/990 = 331/990 (option 3).

The answer is the fraction. ``check`` sums the geometric series exactly.
"""

from fractions import Fraction

PARAMS = {"head": "3", "rep": "34"}
ANSWER = 331 / 990
VARIANTS = [{"rep": "7"}, {"head": "", "rep": "12"}, {"head": "15", "rep": "6"}]
TOL = 1e-12


def solve(head="3", rep="34"):
    whole = int(head + rep)
    pre = int(head) if head else 0
    return float(Fraction(whole - pre, (10 ** len(rep) - 1) * 10 ** len(head)))


def check(head="3", rep="34"):
    v = Fraction(int(head), 10 ** len(head)) if head else Fraction(0)
    r = Fraction(int(rep), 10 ** (len(head) + len(rep)))
    v += r / (1 - Fraction(1, 10 ** len(rep)))
    return float(v)
