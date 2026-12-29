"""Q93: only A travels in the blood to act on a far target as a signal (ก)."""

PICTURE = {
    'hormone': 'hormone',
    'near': 'local',
    'clot': 'clotting',
    'nerve': 'nerve',
}
# substance: how it works
FACTS = {
    'hormone': 'a heart substance travels in the blood to a far vessel',
    'local': 'a stomach cell acts on the cell beside it',
    'clotting': 'a liver protein becomes an enzyme that makes fibrin',
    'nerve': 'a nerve ending releases it onto a muscle',
}
WANTED = {
    'hormone': lambda f: "in the blood to a far" in f,
    'near': lambda f: "beside" in f,
    'clot': lambda f: "fibrin" in f,
    'nerve': lambda f: "nerve" in f,
}


def solve(case='hormone', parts=('hormone', 'local', 'clotting', 'nerve')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='hormone', parts=('hormone', 'local', 'clotting', 'nerve')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """A hormone is a signal and travels in the blood."""
    substances = {"A": (True, True), "B": (False, True), "C": (True, False)}       # (in the blood, a signal to cells)
    hormones = {name for name, traits in substances.items() if all(traits)}
    return [mark for mark, names in {"ก": "A", "ข": "B", "ค": "AC", "ง": "BC"}.items() if set(names) == hormones]


PARAMS = {"case": 'hormone', "parts": ('hormone', 'local', 'clotting', 'nerve')}
VARIANTS = [{"case": c, "parts": ('clotting', 'hormone', 'nerve', 'local')} for c in PICTURE if c != 'hormone']
ANSWER = solve(**PARAMS)
