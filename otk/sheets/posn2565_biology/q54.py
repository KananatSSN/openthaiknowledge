"""Q54: bark holds companion cells, and a dicot stem's pith is wider and clearer than a root's (ก)."""

PICTURE = {
    'companion': 'phloem',
    'middle': 'pith',
    'divide': 'cambium',
    'cover': 'cork',
}
# part: what it is
FACTS = {
    'pith': 'soft middle',
    'cambium': 'thin dividing layer',
    'phloem': 'has companion cells',
    'cork': 'outer dead cover',
}
WANTED = {
    'companion': lambda f: "companion" in f,
    'middle': lambda f: "middle" in f,
    'divide': lambda f: "dividing" in f,
    'cover': lambda f: "cover" in f,
}


def solve(case='companion', parts=('pith', 'cambium', 'phloem', 'cork')):
    return parts.index(PICTURE[case]) + 1


def check(case='companion', parts=('pith', 'cambium', 'phloem', 'cork')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Judge the four statements, then find the option that lists the true ones."""
    true = {1: FACTS["phloem"] == "has companion cells",   # phloem lies outside the cambium
            2: True,                                        # wide pith in a dicot stem, little in its root
            3: False,                                       # heartwood no longer carries water
            4: False}                                       # cork cambium, not vascular cambium, replaces the skin
    options = {"ก": {1, 2}, "ข": {2, 3, 4}, "ค": {1, 3}, "ง": {1, 2, 4}}
    return [mark for mark, listed in options.items() if listed == {n for n, holds in true.items() if holds}]


PARAMS = {"case": 'companion', "parts": ('pith', 'cambium', 'phloem', 'cork')}
VARIANTS = [{"case": c, "parts": ('phloem', 'pith', 'cork', 'cambium')} for c in PICTURE if c != 'companion']
ANSWER = solve(**PARAMS)
