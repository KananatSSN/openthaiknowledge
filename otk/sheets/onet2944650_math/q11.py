"""ข้อ 11 — Joy plays the flute, so the drum, so the zither. Whether Joy plays the fiddle is open.

``check`` goes through what Joy may play."""
from itertools import product

PARAMS = {'flute': True}
ANSWER = 1
VARIANTS = [{'flute': False}]


def solve(flute=True):
    return 1 if flute else 0


def check(flute=True):
    ok = {1, 2, 3, 4, 5}
    for drum, zither, fiddle in product((True, False), repeat=3):
        if (flute and not drum) or (drum and not zither):
            continue                            # "some flute players fiddle" can hold for someone else
        t = (zither, fiddle, not zither, not fiddle, not drum)
        ok -= {i for i, v in enumerate(t, 1) if not v}
    return ok.pop() if ok else 0
