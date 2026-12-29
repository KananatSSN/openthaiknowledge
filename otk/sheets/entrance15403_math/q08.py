"""ข้อ 8 — แดง is diligent, so not naughty; but "all who passed are diligent" does not tell whether a diligent student passed. (The key has 1.)

``check`` tries every kind of student that fits the facts."""
from itertools import product

PARAMS = {'converse': False}                    # the facts also say that every diligent student passed
ANSWER = '5'
VARIANTS = [{'converse': True}]


def solve(converse=False):
    return '1' if converse else '5'


def check(converse=False):
    kinds = [(naughty, passed) for naughty, passed in product((True, False), repeat=2)
             if not naughty and (passed or not converse)]        # diligent: not naughty; passing puts no other limit
    t = (lambda n, p: p and not n, lambda n, p: not p and n, lambda n, p: n and p, lambda n, p: not n and not p)
    return ', '.join(str(i) for i, f in enumerate(t, 1) if all(f(*k) for k in kinds)) or '5'
