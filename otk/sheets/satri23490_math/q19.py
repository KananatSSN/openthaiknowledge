"""ข้อ 19 — Kung saved 155 notes, Ploy 135 and Him 145: the gap is 20 notes, 400 baht.

The answer is the gap in baht. ``check`` adds note by note."""

PARAMS = {'kung': (60, 40, 25, 30), 'ploy': (45, 60, 10, 20), 'him': (30, 40, 35, 40), 'note': 20}
ANSWER = 400
VARIANTS = [{'note': 50}, {'him': (30, 40, 35, 80)}, {'ploy': (45, 60, 30, 20)}]


def solve(kung=(60, 40, 25, 30), ploy=(45, 60, 10, 20), him=(30, 40, 35, 40), note=20):
    t = [sum(kung), sum(ploy), sum(him)]
    return (max(t) - min(t)) * note


def check(kung=(60, 40, 25, 30), ploy=(45, 60, 10, 20), him=(30, 40, 35, 40), note=20):
    t = [sum(note for q in p for _ in range(q)) for p in (kung, ploy, him)]
    return max(t) - min(t)
