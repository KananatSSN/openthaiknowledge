"""Q84: multiple alleles are more than two kinds in the population (ง)."""

PICTURE = {
    'many': 'many',
    'couple': 'couple',
    'single': 'single',
    'triple': 'triple',
}
# group: (kinds of allele in the group, most kinds in one rabbit, copies in each rabbit)
FACTS = {
    'many': (4, 2, 2),
    'couple': (2, 2, 2),
    'single': (1, 1, 2),
    'triple': (3, 3, 3),
}
WANTED = {
    'many': lambda f: f[0] > 2 and f[2] == 2,
    'couple': lambda f: f[0] == 2,
    'single': lambda f: f[0] == 1,
    'triple': lambda f: f[2] == 3,
}


def solve(case='many', parts=('many', 'couple', 'single', 'triple')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='many', parts=('many', 'couple', 'single', 'triple')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What multiple alleles mean."""
    group, body, _ = FACTS["many"]
    options = {"ก": ("body", 3), "ข": ("body", 2), "ค": ("group", 2), "ง": ("group", 3)}
    size = {"group": group, "body": body}
    # A single body always has at most two, so only the group's count tells the case apart.
    return [mark for mark, (where, least) in options.items() if where == "group" and least > 2 and size[where] >= least]


PARAMS = {"case": 'many', "parts": ('many', 'couple', 'single', 'triple')}
VARIANTS = [{"case": c, "parts": ('single', 'many', 'triple', 'couple')} for c in PICTURE if c != 'many']
ANSWER = solve(**PARAMS)
