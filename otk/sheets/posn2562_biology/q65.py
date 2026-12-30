"""Q65: endoderm makes the liver (ก)."""

PICTURE = {
    'inner': 'inner',
    'outer': 'outer',
    'middle': 'middle',
    'rod': 'rod',
}
# dyed part: (layer, where the dye turns up)
FACTS = {
    'inner': ('endoderm', 'gut and liver'),
    'outer': ('ectoderm', 'skin and nerve cord'),
    'middle': ('mesoderm', 'heart and muscle blocks'),
    'rod': ('mesoderm', 'notochord'),
}
WANTED = {
    'inner': lambda f: f[0] == "endoderm",
    'outer': lambda f: f[0] == "ectoderm",
    'middle': lambda f: "heart" in f[1],
    'rod': lambda f: f[1] == "notochord",
}


def solve(case='inner', parts=('inner', 'outer', 'middle', 'rod')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='inner', parts=('inner', 'outer', 'middle', 'rod')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which listed organ grows from the endoderm."""
    grows = {organ: layer for layer, organs in FACTS.values() for organ in organs.split(" and ")}
    options = {"ก": "liver", "ข": "nerve cord", "ค": "heart", "ง": "notochord"}
    return [mark for mark, organ in options.items() if grows[organ] == "endoderm"]


PARAMS = {"case": 'inner', "parts": ('inner', 'outer', 'middle', 'rod')}
VARIANTS = [{"case": c, "parts": ('middle', 'inner', 'rod', 'outer')} for c in PICTURE if c != 'inner']
ANSWER = solve(**PARAMS)
