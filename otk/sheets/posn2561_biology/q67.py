"""Q67: like mammals, silverfish grow with no change of form (ข)."""

PICTURE = {
    'none': 'same',
    'part': 'part',
    'full': 'full',
    'pond': 'pond',
}
# animal: (name, how much the shape changes)
FACTS = {
    'same': ('silverfish', 'only the size changes'),
    'part': ('giant water bug', 'wings grow bit by bit'),
    'full': ('bee', 'a resting pupa between larva and adult'),
    'pond': ('frog', 'gills and tail give way to lungs and legs'),
}
WANTED = {
    'none': lambda f: "only the size" in f[1],
    'part': lambda f: "bit by bit" in f[1],
    'full': lambda f: "pupa" in f[1],
    'pond': lambda f: "gills" in f[1],
}


def solve(case='none', parts=('same', 'part', 'full', 'pond')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='none', parts=('same', 'part', 'full', 'pond')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The animal that grows as mammals do."""
    options = {"ก": "bee", "ข": "silverfish", "ค": "frog", "ง": "giant water bug"}
    change = dict(FACTS.values())
    return [mark for mark, name in options.items() if change[name].startswith("only the size")]


PARAMS = {"case": 'none', "parts": ('same', 'part', 'full', 'pond')}
VARIANTS = [{"case": c, "parts": ('full', 'same', 'pond', 'part')} for c in PICTURE if c != 'none']
ANSWER = solve(**PARAMS)
