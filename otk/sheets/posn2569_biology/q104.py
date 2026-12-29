"""Q104: red algae hold phycobilins as well as carotenoids (ข)."""

PICTURE = {
    'red': 'red',
    'green': 'green',
    'diatom': 'diatom',
    'kelp': 'kelp',
}
# alga: (special pigment, body)
FACTS = {
    'green': ('chlorophyll b', 'leafy sheet'),
    'red': ('phycobilin', 'branched'),
    'diatom': ('chlorophyll c', 'single cell with a glass wall'),
    'kelp': ('chlorophyll c', 'large, with floats'),
}
WANTED = {
    'red': lambda f: f[0] == "phycobilin",
    'green': lambda f: f[0] == "chlorophyll b",
    'diatom': lambda f: "glass" in f[1],
    'kelp': lambda f: "floats" in f[1],
}


def solve(case='red', parts=('green', 'red', 'diatom', 'kelp')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='red', parts=('green', 'red', 'diatom', 'kelp')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which printed alga holds both phycobilin and carotenoid?"""
    holds = {"ก": {"chlorophyll b", "carotenoid"}, "ข": {"phycobilin", "carotenoid"}, "ค": {"chlorophyll c", "carotenoid"}, "ง": {"chlorophyll c", "carotenoid"}}
    return [option for option, pigments in holds.items() if {"phycobilin", "carotenoid"} <= pigments]


PARAMS = {"case": 'red', "parts": ('green', 'red', 'diatom', 'kelp')}
VARIANTS = [{"case": c, "parts": ('diatom', 'green', 'kelp', 'red')} for c in PICTURE if c != 'red']
ANSWER = solve(**PARAMS)
