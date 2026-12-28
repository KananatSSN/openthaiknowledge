"""Q89: thyroxine does not drive the making of calcium-regulating hormones (ข); calcitonin comes from other cells of the
thyroid and answers to calcium in the blood."""

PICTURE = {
    'calcium': 'c_cell',
    'thyroxine': 'follicle_cell',
    'store': 'colloid',
    'carry': 'capillary',
}
# part: what it does
FACTS = {
    'follicle_cell': 'makes thyroxine',
    'colloid': 'stores thyroglobulin',
    'c_cell': 'makes calcitonin',
    'capillary': 'carries hormones away',
}
WANTED = {
    'calcium': lambda f: "calcitonin" in f,
    'thyroxine': lambda f: "thyroxine" in f,
    'store': lambda f: "stores" in f,
    'carry': lambda f: "carries" in f,
}


def solve(case='calcium', parts=('follicle_cell', 'colloid', 'c_cell', 'capillary')):
    return parts.index(PICTURE[case]) + 1


def check(case='calcium', parts=('follicle_cell', 'colloid', 'c_cell', 'capillary')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'calcium', "parts": ('follicle_cell', 'colloid', 'c_cell', 'capillary')}
VARIANTS = [{"case": c, "parts": ('c_cell', 'follicle_cell', 'capillary', 'colloid')} for c in PICTURE if c != 'calcium']
ANSWER = solve(**PARAMS)
