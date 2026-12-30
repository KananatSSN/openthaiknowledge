"""Q72: the cone shape of taiga trees lets snow and ice slide off (ก)."""

PICTURE = {
    'spruce': 'spruce',
    'acacia': 'acacia',
    'kapok': 'kapok',
    'willow': 'willow',
}
# tree: (biome, shape)
FACTS = {
    'spruce': ('taiga', 'narrow cone that sheds snow'),
    'acacia': ('savanna', 'flat top above browsing mouths'),
    'kapok': ('rainforest', 'tall trunk on wide buttress roots'),
    'willow': ('tundra', 'low mat under the wind'),
}
WANTED = {
    'spruce': lambda f: "snow" in f[1],
    'acacia': lambda f: f[0] == "savanna",
    'kapok': lambda f: f[0] == "rainforest",
    'willow': lambda f: f[0] == "tundra",
}


def solve(case='spruce', parts=('spruce', 'acacia', 'kapok', 'willow')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='spruce', parts=('spruce', 'acacia', 'kapok', 'willow')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What the crown of a taiga tree is shaped for."""
    shape = next(shape for biome, shape in FACTS.values() if biome == "taiga")
    options = {"ก": "snow", "ข": "light", "ค": "insects", "ง": "warmth"}
    return [mark for mark, factor in options.items() if factor in shape]


PARAMS = {"case": 'spruce', "parts": ('spruce', 'acacia', 'kapok', 'willow')}
VARIANTS = [{"case": c, "parts": ('kapok', 'spruce', 'willow', 'acacia')} for c in PICTURE if c != 'spruce']
ANSWER = solve(**PARAMS)
