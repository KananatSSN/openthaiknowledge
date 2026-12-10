"""ข้อ 18 — the trip takes 8.5 + 3 + 11.5 = 23 hours, landing at Friday 18.30 Thai time; Los Angeles is 15 hours behind Thailand:
Friday 03.30 (option 3).

The answer is the option. Times are minutes from Thursday 00.00. ``check`` advances the clocks minute by minute."""

PARAMS = {'depart': 1170, 'legs': (510, 180, 690), 'la_behind': 900, 'opts': (210, 270, 1650, 1710)}
ANSWER = 3
VARIANTS = [{'depart': 1230, 'opts': (210, 270, 1710, 1650)}, {'legs': (510, 120, 690), 'opts': (210, 270, 1650, 1590)}, {'la_behind': 840, 'opts': (210, 1710, 1650, 270)}]


def solve(depart=1170, legs=(510, 180, 690), la_behind=900, opts=(210, 270, 1650, 1710)):
    t = depart + sum(legs) - la_behind
    return opts.index(t) + 1 if t in opts else 0


def check(depart=1170, legs=(510, 180, 690), la_behind=900, opts=(210, 270, 1650, 1710)):
    thai = depart
    for leg in legs:
        for _ in range(leg):
            thai += 1
    la = thai - la_behind
    return opts.index(la) + 1 if la in opts else 0
