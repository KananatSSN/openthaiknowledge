"""Q38: Clostridium is the genus behind tetanus (ค)."""

PICTURE = {
    'tetanus': 'clostridium',
    'bare': 'mycoplasma',
    'coil': 'leptospira',
    'hot': 'archaea',
}
# group: how it looks or lives
FACTS = {
    'clostridium': 'rod with a spore at the end',
    'mycoplasma': 'no wall',
    'leptospira': 'thin tight coil with hooked ends',
    'archaea': 'lives in a boiling spring',
}
WANTED = {
    'tetanus': lambda f: "spore" in f,
    'bare': lambda f: "no wall" in f,
    'coil': lambda f: "coil" in f,
    'hot': lambda f: "boiling" in f,
}


def solve(case='tetanus', parts=('clostridium', 'mycoplasma', 'leptospira', 'archaea')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='tetanus', parts=('clostridium', 'mycoplasma', 'leptospira', 'archaea')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'tetanus', "parts": ('clostridium', 'mycoplasma', 'leptospira', 'archaea')}
VARIANTS = [{"case": c, "parts": ('leptospira', 'clostridium', 'archaea', 'mycoplasma')} for c in PICTURE if c != 'tetanus']
ANSWER = solve(**PARAMS)
