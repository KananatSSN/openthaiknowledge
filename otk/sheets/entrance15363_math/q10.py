"""ข้อ 10 — ก false means p, q true and r false, and then (p ∨ q) → r is false; ข false means q false and r true, and then ~q is true.

``check`` goes through the truth table."""
from itertools import product

PARAMS = {'first': True, 'second': False}
ANSWER = 'ไม่มี'
VARIANTS = [{'first': False}, {'second': True}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(first=True, second=False):
    return _label(first is False, second is True)


def check(first=True, second=False):
    a, b = set(), set()
    for p, q, r in product((True, False), repeat=3):
        if p and not r and q and p and q:
            a.add(not (p or q) or r)
        if not (q or not r):
            b.add(not (p or not q or r) or not q)
    return _label(a == {first}, b == {second})
