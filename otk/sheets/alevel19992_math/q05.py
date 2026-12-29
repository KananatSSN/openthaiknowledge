"""ข้อ 5 — The false implication gives "not watering" and "washed" true, so ปิติ swept; "not swept or watered" is false.

The parameters are the truth values of the two given statements. ``check`` lists the cases that fit."""
from itertools import product

PARAMS = {'either': True, 'implies': False}
ANSWER = 'ปิติไม่ได้กวาดบ้านหรือปิติรดน้ำต้นไม้'
VARIANTS = [{'either': False}, {'either': False, 'implies': True}]
OPTIONS = {
    'ปิติกวาดบ้านก็ต่อเมื่อปิติซักผ้า': lambda s, w, c: s == c,
    'ปิติกวาดบ้านและปิติไม่ได้รดน้ำต้นไม้': lambda s, w, c: s and not w,
    'ปิติไม่ได้รดน้ำต้นไม้และปิติซักผ้า': lambda s, w, c: not w and c,
    'ปิติไม่ได้กวาดบ้านหรือปิติรดน้ำต้นไม้': lambda s, w, c: not s or w,
    'ปิติไม่ได้รดน้ำต้นไม้หรือปิติไม่ได้ซักผ้า': lambda s, w, c: not w or not c,
}


def solve(either=True, implies=False):
    # s: swept, w: watered, c: washed clothes
    w = False                                    # both cases below force "not watered"
    s = either
    c = not implies
    return ', '.join(o for o, f in OPTIONS.items() if not f(s, w, c))


def check(either=True, implies=False):
    rows = [(s, w, c) for s, w, c in product((True, False), repeat=3)
            if (s or w) == either and (w or not c) == implies]
    return ', '.join(o for o, f in OPTIONS.items() if all(not f(*row) for row in rows))
