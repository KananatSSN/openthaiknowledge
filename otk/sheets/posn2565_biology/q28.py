"""Q28: a flowering plant's ovule has no archegonium; the other three come from mitosis in the embryo sac (ข)."""

PICTURE = {
    'egg': 'egg',
    'helper': 'synergid',
    'middle': 'central',
    'far': 'antipodal',
}
# cell: its part
FACTS = {
    'egg': 'joins one sperm to make the embryo',
    'synergid': 'guides the pollen tube',
    'central': 'two nuclei, makes the endosperm',
    'antipodal': 'three cells far from the opening',
}
WANTED = {
    'egg': lambda f: "embryo" in f,
    'helper': lambda f: "guides" in f,
    'middle': lambda f: "two nuclei" in f,
    'far': lambda f: "far" in f,
}


def solve(case='egg', parts=('egg', 'synergid', 'central', 'antipodal')):
    return parts.index(PICTURE[case]) + 1


def check(case='egg', parts=('egg', 'synergid', 'central', 'antipodal')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option that is no cell of a seven-celled embryo sac."""
    options = {"ก": "egg", "ข": "archegonium", "ค": "synergid", "ง": "central"}
    return [mark for mark, cell in options.items() if cell not in FACTS]


PARAMS = {"case": 'egg', "parts": ('egg', 'synergid', 'central', 'antipodal')}
VARIANTS = [{"case": c, "parts": ('central', 'egg', 'antipodal', 'synergid')} for c in PICTURE if c != 'egg']
ANSWER = solve(**PARAMS)
