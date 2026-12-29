"""ข้อ 11 — ก is the contrapositive; ข the denial of s → f is s ∧ ~f.

``check`` compares truth tables."""
from itertools import product

PARAMS = {'join': 'and'}                        # "ฝนตกและคุณแม่อยู่บ้าน" in ก
ANSWER = 'ก, ข'
VARIANTS = [{'join': 'or'}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(join='and'):
    return _label(join == 'and', True)


def check(join='and'):
    first = second = True
    for rain, home, ball in product((True, False), repeat=3):
        p = not (not rain or not home) or ball
        end = (rain and home) if join == 'and' else (rain or home)
        first = first and (ball or end) == p
        second = second and ((not rain or not home) and not ball) == (not p)
    return _label(first, second)
