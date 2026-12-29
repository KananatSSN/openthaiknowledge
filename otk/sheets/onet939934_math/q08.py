"""ข้อ 8 — A person who eats very sweet food is not healthy; Mana is healthy, so Mana does not eat it. Nothing else follows.

``check`` goes through the possible habits of both people."""
from itertools import product

PARAMS = {'mana_healthy': True}
ANSWER = 1
VARIANTS = [{'mana_healthy': False}]


def solve(mana_healthy=True):
    return 1 if mana_healthy else 0             # an unhealthy Mana could eat anything


def check(mana_healthy=True):
    ok = {1, 2, 3, 4, 5}
    for ms, me, ss, se in product((True, False), repeat=4):     # sweet, exercise
        for sweet, moves, healthy in ((ms, me, mana_healthy), (ss, se, False)):
            if (moves and not healthy) or (sweet and healthy):
                break
        else:
            t = (not ms, me, ss, not ss, se)
            ok -= {i for i, v in enumerate(t, 1) if not v}
    return ok.pop() if ok else 0
