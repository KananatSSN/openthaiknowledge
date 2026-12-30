"""Q22: the drawn flower has its ovary under the petals, as the pomegranate does (ค)."""

PICTURE = {
    'below': 'below',
    'above': 'above',
    'lotus': 'lotus',
    'cup': 'cup',
}
# flower: (where the ovary sits, number of pistils drawn)
FACTS = {
    'below': ('under the petals', 1),
    'above': ('over the petals', 1),
    'cup': ('inside a loose cup', 5),
    'lotus': ('sunk in a flat-topped block', 9),
}
WANTED = {
    'below': lambda f: "under" in f[0],
    'above': lambda f: "over" in f[0],
    'lotus': lambda f: "block" in f[0],
    'cup': lambda f: "cup" in f[0],
}


def solve(case='below', parts=('below', 'above', 'cup', 'lotus')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='below', parts=('below', 'above', 'cup', 'lotus')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Match the drawing, an ovary under the petals, with the four plants."""
    plants = {"ก": "above", "ข": "lotus", "ค": "below", "ง": "above"}     # eggplant, lotus, pomegranate, chilli
    return [mark for mark, flower in plants.items() if "under" in FACTS[flower][0]]


PARAMS = {"case": 'below', "parts": ('below', 'above', 'cup', 'lotus')}
VARIANTS = [{"case": c, "parts": ('cup', 'below', 'lotus', 'above')} for c in PICTURE if c != 'below']
ANSWER = solve(**PARAMS)
