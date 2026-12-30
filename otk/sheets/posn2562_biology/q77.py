"""Q77: carnivorous plants suit soils poor in nutrients (ค)."""

PICTURE = {
    'pitcher': 'pitcher',
    'snap': 'snap',
    'sticky': 'sticky',
    'bladder': 'bladder',
}
# trap: how it catches
FACTS = {
    'pitcher': 'slippery jar of digesting juice',
    'snap': 'two lobes that shut',
    'sticky': 'hairs with drops of glue',
    'bladder': 'bag under water that sucks',
}
WANTED = {
    'pitcher': lambda f: "jar" in f,
    'snap': lambda f: "shut" in f,
    'sticky': lambda f: "glue" in f,
    'bladder': lambda f: "sucks" in f,
}


def solve(case='pitcher', parts=('pitcher', 'snap', 'sticky', 'bladder')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pitcher', parts=('pitcher', 'snap', 'sticky', 'bladder')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What prey gives the plant tells what the soil lacks."""
    from_prey, from_leaves = {"nitrogen", "phosphorus"}, {"sugar"}
    lacks = {"ก": "water", "ข": "nothing", "ค": "nitrogen", "ง": "light"}
    return [mark for mark, need in lacks.items() if need in from_prey - from_leaves]


PARAMS = {"case": 'pitcher', "parts": ('pitcher', 'snap', 'sticky', 'bladder')}
VARIANTS = [{"case": c, "parts": ('sticky', 'pitcher', 'bladder', 'snap')} for c in PICTURE if c != 'pitcher']
ANSWER = solve(**PARAMS)
