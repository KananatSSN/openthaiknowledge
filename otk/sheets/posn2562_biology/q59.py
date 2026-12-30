"""Q59: the big empty cells in the centre are xylem (ง)."""

PICTURE = {
    'split': 'split',
    'red': 'red',
    'plain': 'plain',
    'waxed': 'waxed',
}
# flower: (petal colours after a day, what the stem stands in)
FACTS = {
    'plain': (('white',), 'plain water'),
    'red': (('red',), 'red water'),
    'split': (('red', 'blue'), 'red and blue water'),
    'waxed': (('white',), 'red water, stem waxed shut'),
}
WANTED = {
    'split': lambda f: len(f[0]) == 2,
    'red': lambda f: f[0] == ("red",),
    'plain': lambda f: f[1] == "plain water",
    'waxed': lambda f: "waxed" in f[1],
}


def solve(case='split', parts=('plain', 'red', 'split', 'waxed')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='split', parts=('plain', 'red', 'split', 'waxed')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Name the marked cells of the root slice."""
    seen = {"wide": True, "empty": True, "in the centre": True}
    tissue = "xylem" if all(seen.values()) else "phloem"
    options = {"ก": "parenchyma", "ข": "pericycle", "ค": "phloem", "ง": "xylem"}
    return [mark for mark, name in options.items() if name == tissue]


PARAMS = {"case": 'split', "parts": ('plain', 'red', 'split', 'waxed')}
VARIANTS = [{"case": c, "parts": ('split', 'plain', 'waxed', 'red')} for c in PICTURE if c != 'split']
ANSWER = solve(**PARAMS)
