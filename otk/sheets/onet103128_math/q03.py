"""ข้อ 3 — (ก) denies the condition of a ถ้า…แล้ว, which proves nothing; (ข) takes one part away from a หรือ, which is valid.

``both_ways`` turns ถ้า…แล้ว into ก็ต่อเมื่อ. The answer lists the valid arguments. ``check`` lists the truth values."""
from itertools import product

PARAMS = {'both_ways': False}
ANSWER = 'ข'
VARIANTS = [{'both_ways': True}]


def solve(both_ways=False):
    return 'ก, ข' if both_ways else 'ข'


def check(both_ways=False):
    rows = list(product((False, True), repeat=2))
    first = all(not goes for rain, goes in rows
                if rain and ((not rain) == goes if both_ways else rain or goes))
    second = all(wins for works, wins in rows if (works or wins) and not works)
    return ', '.join(n for n, t in (('ก', first), ('ข', second)) if t)
