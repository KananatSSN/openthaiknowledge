"""ข้อ 1.28 — in 4 hours 5 cats eat 60 fish and 7 birds 56: the cats eat 4 more (option 1).

The answer is the option. ``check`` counts hour by hour."""

PARAMS = {'cats': (5, 3), 'birds': (7, 2), 'h': 4}
ANSWER = 1
VARIANTS = [{'birds': (8, 2)}, {'h': 3, 'cats': (5, 3), 'birds': (6, 2)}, {'cats': (4, 3), 'birds': (9, 2)}]


def solve(cats=(5, 3), birds=(7, 2), h=4):
    d = cats[0] * cats[1] * h - birds[0] * birds[1] * h
    opts = [4, -4, 6, -6]
    return opts.index(d) + 1 if d in opts else 0


def check(cats=(5, 3), birds=(7, 2), h=4):
    c = b = 0
    for _ in range(h):
        c += cats[0] * cats[1]
        b += birds[0] * birds[1]
    opts = [4, -4, 6, -6]
    return opts.index(c - b) + 1 if c - b in opts else 0
