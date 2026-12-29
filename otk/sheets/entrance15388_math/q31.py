"""ข้อ 31 — no television, so the rest is taken; then the swim, then the film.

``check`` searches the truth table."""
from itertools import product

PARAMS = {'then_rest': False}                   # 3. no swim → rest is then_rest
ANSWER = '4'
VARIANTS = [{'then_rest': True}]


def solve(then_rest=False):
    # with "then he rests" nothing follows about the swim
    return 'ไม่มี' if then_rest else '4'


def check(then_rest=False):
    left = {1, 2, 3, 4}
    for swim, film, tv, rest in product((True, False), repeat=4):
        if (not swim or film) and not tv and (swim or rest == then_rest) and (rest or tv):
            left &= {i for i, t in enumerate((not rest, not swim, swim and not film, rest and film), 1) if t}
    return ', '.join(map(str, sorted(left))) or 'ไม่มี'
