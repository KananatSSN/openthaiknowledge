"""ข้อ 83 — Khem's words clash with both Keng's (Khem likes tulips) and Khom's (Khem carried one early), and only one boy may lie: Khem.

``check`` tests each boy against the facts that can be combined; more = False cuts Khem's words down to "it was not me"."""
from itertools import product

PARAMS = {'more': True}
ANSWER = 'เข้ม'
VARIANTS = [{'more': False}]


def solve(more=True):
    # without a clash nobody can be singled out
    return 'เข้ม' if more else 'ข้อมูลไม่พอ'


def check(more=True):
    boys = ('เก่ง', 'เข้ม', 'คม')
    possible = set()
    # facts: Khem likes tulips, Khem had seen tulips, Khem carried one early, Khem came late
    for who, likes, seen, early, came_late in product(boys, *[(True, False)] * 4):
        if (likes and not seen) or (early and (came_late or not seen)):
            continue
        says = {'เก่ง': likes, 'เข้ม': not more or (not seen and came_late), 'คม': early}
        if all(says[b] for b in boys if b != who):
            possible.add(who)
    return possible.pop() if len(possible) == 1 else 'ข้อมูลไม่พอ'
