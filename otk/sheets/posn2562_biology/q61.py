"""Q61: with pores shut and plenty of water, root pressure still moves water (ข)."""

PICTURE = {
    'weeping': 'weeping',
    'steaming': 'steaming',
    'drooping': 'drooping',
    'waiting': 'waiting',
}
# plant: (pores open, soil wet, what is seen)
FACTS = {
    'weeping': (False, True, 'drops along the leaf edges'),
    'steaming': (True, True, 'vapour leaves the leaves'),
    'drooping': (True, False, 'leaves hang down'),
    'waiting': (False, False, 'nothing leaves the leaves'),
}
WANTED = {
    'weeping': lambda f: not f[0] and f[1],
    'steaming': lambda f: f[0] and f[1],
    'drooping': lambda f: f[0] and not f[1],
    'waiting': lambda f: not f[0] and not f[1],
}


def solve(case='weeping', parts=('weeping', 'steaming', 'drooping', 'waiting')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='weeping', parts=('weeping', 'steaming', 'drooping', 'waiting')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Pores shut and soil wet: which push or pull still works."""
    pores_open, wet = FACTS["weeping"][:2]
    forces = set()
    if pores_open:
        forces.add("pull")
    if wet:
        forces.add("root")
    rows = {"ก": set(), "ข": {"root"}, "ค": {"pull"}, "ง": {"pull", "capillary"}}
    return [mark for mark, row in rows.items() if row == forces]


PARAMS = {"case": 'weeping', "parts": ('weeping', 'steaming', 'drooping', 'waiting')}
VARIANTS = [{"case": c, "parts": ('drooping', 'weeping', 'waiting', 'steaming')} for c in PICTURE if c != 'weeping']
ANSWER = solve(**PARAMS)
