"""Q99: free-living and parasitic threadlike roundworms have a plain gut (ง)."""

PICTURE = {
    'tube': 'tube',
    'parts': 'parts',
    'branches': 'branches',
    'sac': 'sac',
}
# gut: (openings, shape)
FACTS = {
    'tube': (2, 'plain tube'),
    'parts': (2, 'tube with separate parts'),
    'branches': (1, 'branched'),
    'sac': (1, 'simple sac'),
}
WANTED = {
    'tube': lambda f: f == (2, "plain tube"),
    'parts': lambda f: "separate parts" in f[1],
    'branches': lambda f: f[1] == "branched",
    'sac': lambda f: f[1] == "simple sac",
}


def solve(case='tube', parts=('tube', 'parts', 'branches', 'sac')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='tube', parts=('tube', 'parts', 'branches', 'sac')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


#: Which animals of the options have a gut with separate working parts.
PARTED = {"earthworm": True, "roundworm": False, "shrimp": True, "insect": True}


def paper():
    """The pair whose guts are both without separate parts."""
    options = {"ก": ("earthworm", "roundworm"), "ข": ("shrimp", "insect"), "ค": ("insect", "earthworm"), "ง": ("roundworm", "roundworm")}
    return [mark for mark, pair in options.items() if not any(PARTED[animal] for animal in pair)]


PARAMS = {"case": 'tube', "parts": ('tube', 'parts', 'branches', 'sac')}
VARIANTS = [{"case": c, "parts": ('branches', 'tube', 'sac', 'parts')} for c in PICTURE if c != 'tube']
ANSWER = solve(**PARAMS)
