"""ข้อ 18 — right (90°) < obtuse (90°–180°) < reflex (over 180°): option 3; the others misplace acute or right angles.

The answer is the option in increasing order. Angle kinds are given by name. ``check`` uses a sample angle of each kind."""

PARAMS = {'opts': (('right', 'acute', 'obtuse'), ('acute', 'reflex', 'obtuse'), ('right', 'obtuse', 'reflex'), ('acute', 'obtuse', 'right'))}
ANSWER = 3
VARIANTS = [{'opts': (('acute', 'right'), ('right', 'acute'))}, {'opts': (('obtuse', 'acute'), ('reflex', 'right'), ('acute', 'right', 'reflex'))}, {'opts': (('reflex', 'obtuse'), ('acute', 'obtuse'))}]


def solve(opts=(('right', 'acute', 'obtuse'), ('acute', 'reflex', 'obtuse'), ('right', 'obtuse', 'reflex'), ('acute', 'obtuse', 'right'))):
    rank = {"acute": 0, "right": 1, "obtuse": 2, "straight": 3, "reflex": 4}
    sts = [all(rank[a] < rank[b] for a, b in zip(o, o[1:])) for o in opts]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(opts=(('right', 'acute', 'obtuse'), ('acute', 'reflex', 'obtuse'), ('right', 'obtuse', 'reflex'), ('acute', 'obtuse', 'right'))):
    lo = {"acute": (0, 90), "right": (90, 90), "obtuse": (90, 180), "straight": (180, 180), "reflex": (180, 360)}
    sts = [all(lo[a][1] <= lo[b][0] and lo[a] != lo[b] for a, b in zip(o, o[1:])) for o in opts]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
