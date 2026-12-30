"""Q29: the anther has four pollen sacs, and the arrow points at diploid microspore mother cells (ข)."""

PICTURE = {
    'mother': 'mother',
    'feeds': 'tapetum',
    'veins': 'bundle',
    'skin': 'skin',
}
# part: what it is
FACTS = {
    'mother': 'cells that divide by meiosis',
    'tapetum': 'layer that feeds the pollen',
    'bundle': 'veins that bring food',
    'skin': 'outer covering',
}
WANTED = {
    'mother': lambda f: "meiosis" in f,
    'feeds': lambda f: "feeds" in f,
    'veins': lambda f: "veins" in f,
    'skin': lambda f: "outer" in f,
}


def solve(case='mother', parts=('mother', 'tapetum', 'bundle', 'skin')):
    return parts.index(PICTURE[case]) + 1


def check(case='mother', parts=('mother', 'tapetum', 'bundle', 'skin')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which of the four statements on the anther are true, and the option that lists them."""
    sacs, sets_in_mother_cell, whorl, stalk = 4, 2, "androecium", "filament"
    true = {n for n, holds in {1: sacs == 4, 2: sets_in_mother_cell == 2, 3: whorl == "gynoecium", 4: stalk == "style"}.items() if holds}
    return [mark for mark, said in {"ก": {1}, "ข": {1, 2}, "ค": {1, 2, 3}, "ง": {1, 2, 3, 4}}.items() if said == true]


PARAMS = {"case": 'mother', "parts": ('mother', 'tapetum', 'bundle', 'skin')}
VARIANTS = [{"case": c, "parts": ('bundle', 'mother', 'skin', 'tapetum')} for c in PICTURE if c != 'mother']
ANSWER = solve(**PARAMS)
