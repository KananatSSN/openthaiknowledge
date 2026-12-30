"""ข้อ 6 — Stickers 2, 9 and 11.

``check`` keeps the stickers step by step; f lists shape, colour and eyes."""
PARAMS = {'f': ('tg1', 'sg4', 'tg1', 'sw3', 'cw3', 'tg4', 'sw1', 'cg1', 'sg3', 'cg4', 'sg3', 'sg2')}
ANSWER = 3
VARIANTS = [{'f': ('tg1', 'sg4', 'tg1', 'sg3', 'cw3', 'tg4', 'sw1', 'cg1', 'sg3', 'cg4', 'sg3', 'sg2')}]


def solve(f=('tg1', 'sg4', 'tg1', 'sw3', 'cw3', 'tg4', 'sw1', 'cg1', 'sg3', 'cg4', 'sg3', 'sg2')):
    return sum(x[0] == 's' and x[1] != 'w' and int(x[2]) > 2 for x in f)


def check(f=('tg1', 'sg4', 'tg1', 'sw3', 'cw3', 'tg4', 'sw1', 'cg1', 'sg3', 'cg4', 'sg3', 'sg2')):
    left = [x for x in f if x.startswith('s')]
    left = [x for x in left if 'w' not in x]
    return len(left) - sum(x[-1] in '12' for x in left)

