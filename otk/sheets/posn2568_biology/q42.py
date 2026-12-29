"""Q42: procambium gives primary xylem, vascular cambium gives secondary phloem in bark, protoderm the epidermis, ground meristem collenchyma (ค)."""

PICTURE = {
    'skin': 'protoderm',
    'wood': 'procambium',
    'corner': 'ground',
    'source': 'apical',
}
# region: tissues it becomes
FACTS = {
    'apical': ('protoderm', 'procambium', 'ground meristem'),
    'protoderm': ('epidermis',),
    'procambium': ('primary xylem', 'primary phloem'),
    'ground': ('pith', 'cortex', 'collenchyma'),
}
WANTED = {
    'skin': lambda f: "epidermis" in f,
    'wood': lambda f: "primary xylem" in f,
    'corner': lambda f: "collenchyma" in f,
    'source': lambda f: "protoderm" in f,
}


def solve(case='skin', parts=('apical', 'protoderm', 'procambium', 'ground')):
    return parts.index(PICTURE[case]) + 1


def check(case='skin', parts=('apical', 'protoderm', 'procambium', 'ground')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'skin', "parts": ('apical', 'protoderm', 'procambium', 'ground')}
VARIANTS = [{"case": c, "parts": ('procambium', 'apical', 'ground', 'protoderm')} for c in PICTURE if c != 'skin']
ANSWER = solve(**PARAMS)
