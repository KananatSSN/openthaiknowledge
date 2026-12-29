"""Q9: chitin belongs to arthropods and fungi, not to a banana peel (ค)."""

PICTURE = {
    'absent': 'chitin',
    'glue': 'pectin',
    'fibre': 'cellulose',
    'store': 'amylopectin',
}
# polysaccharide: where it is found
FACTS = {
    'pectin': 'glue between plant cells',
    'cellulose': 'straight fibres of a plant wall',
    'chitin': 'shell of a crab',
    'amylopectin': 'branched store in a plastid',
}
WANTED = {
    'absent': lambda f: "plant" not in f and "plastid" not in f,
    'glue': lambda f: "glue" in f,
    'fibre': lambda f: "fibres" in f,
    'store': lambda f: "branched" in f,
}


def solve(case='absent', parts=('pectin', 'cellulose', 'chitin', 'amylopectin')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='absent', parts=('pectin', 'cellulose', 'chitin', 'amylopectin')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'absent', "parts": ('pectin', 'cellulose', 'chitin', 'amylopectin')}
VARIANTS = [{"case": c, "parts": ('chitin', 'pectin', 'amylopectin', 'cellulose')} for c in PICTURE if c != 'absent']
ANSWER = solve(**PARAMS)
