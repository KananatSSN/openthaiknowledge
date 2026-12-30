"""ข้อ 3 — Mangosteen from box 5, apple from 3, orange from 1. The answer is the option number.

``check`` takes out boxes with one kind left; o lists the options, with G the mango."""
from itertools import permutations

PARAMS = {'o': 'OAMBG'}
ANSWER = 4
VARIANTS = [{'o': 'AMBGO'}]


def solve(o='OAMBG'):
    boxes = ('OA', 'OAMB', 'MA', 'OBMGA', 'M')
    good = {t[1] for t in permutations('OAMBG') if all(x in b for x, b in zip(t, boxes))}
    assert len(good) == 1
    return o.index(good.pop()) + 1


def check(o='OAMBG'):
    boxes = {1: set('OA'), 2: set('OAMB'), 3: set('MA'), 4: set('OBMGA'), 5: set('M')}
    taken = {}
    while boxes:
        k = min(boxes, key=lambda b: len(boxes[b]))
        (x,) = boxes.pop(k)
        taken[k] = x
        for s in boxes.values():
            s.discard(x)
    return o.find(taken[2]) + 1

