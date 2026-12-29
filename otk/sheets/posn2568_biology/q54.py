"""Q54: the small intestine is longer in plant eaters, so its length does depend on food (ค is wrong)."""

PICTURE = {
    'grind': 'chicken',
    'hind': 'rabbit',
    'fore': 'cow',
    'none': 'human',
}
# gut: (where cellulose is fermented most, stomach chambers, gizzard)
FACTS = {
    'human': ('none', 1, False),
    'rabbit': ('caecum', 1, False),
    'chicken': ('caecum', 1, True),
    'cow': ('rumen', 4, False),
}
WANTED = {
    'grind': lambda f: f[2],
    'hind': lambda f: f[0] == "caecum" and not f[2],
    'fore': lambda f: f[1] == 4,
    'none': lambda f: f[0] == "none",
}


def solve(case='grind', parts=('human', 'rabbit', 'chicken', 'cow')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='grind', parts=('human', 'rabbit', 'chicken', 'cow')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'grind', "parts": ('human', 'rabbit', 'chicken', 'cow')}
VARIANTS = [{"case": c, "parts": ('chicken', 'human', 'cow', 'rabbit')} for c in PICTURE if c != 'grind']
ANSWER = solve(**PARAMS)
