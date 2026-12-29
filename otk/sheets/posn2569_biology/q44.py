"""Q44: which two meristems are not found in the same plant? Vascular cambium and intercalary meristem (ง): the
first belongs to woody dicots, the second to grasses."""

PICTURE = {
    'only in the grass': 'intercalary',
    'only in the tree': 'vascular_cambium',
    'new leaves': 'shoot_tip',
    'longer roots': 'root_tip',
}
# meristem: (plants that have it, what its cells do)
FACTS = {
    'shoot_tip': ({'tree', 'grass'}, 'leaves and stem'),
    'intercalary': ({'grass'}, 'longer internodes'),
    'vascular_cambium': ({'tree'}, 'thicker stem'),
    'root_tip': ({'tree', 'grass'}, 'longer roots'),
}
WANTED = {
    'only in the grass': lambda f: f[0] == {"grass"},
    'only in the tree': lambda f: f[0] == {"tree"},
    'new leaves': lambda f: "leaves" in f[1],
    'longer roots': lambda f: "roots" in f[1],
}


def solve(case='only in the grass', parts=('shoot_tip', 'intercalary', 'vascular_cambium', 'root_tip')):
    return parts.index(PICTURE[case]) + 1


def check(case='only in the grass', parts=('shoot_tip', 'intercalary', 'vascular_cambium', 'root_tip')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The printed pairs that share no plant; cork cambium goes with vascular cambium."""
    plants = {part: fact[0] for part, fact in FACTS.items()} | {"cork_cambium": {"tree"}}
    pairs = {"ก": ("shoot_tip", "root_tip"), "ข": ("shoot_tip", "intercalary"),
             "ค": ("vascular_cambium", "cork_cambium"), "ง": ("vascular_cambium", "intercalary")}
    return [option for option, (one, two) in pairs.items() if not plants[one] & plants[two]]


PARAMS = {"case": 'only in the grass', "parts": ('shoot_tip', 'intercalary', 'vascular_cambium', 'root_tip')}
VARIANTS = [{"case": c, "parts": ('vascular_cambium', 'shoot_tip', 'root_tip', 'intercalary')} for c in PICTURE if c != 'only in the grass']
ANSWER = solve(**PARAMS)
