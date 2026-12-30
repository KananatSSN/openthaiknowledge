"""Q93: both use skin, and only the earthworm has blood to carry gas (ก: A and B)."""

PICTURE = {
    'skin_blood': 'earthworm',
    'skin_only': 'planarian',
    'gills': 'fish',
    'tubes': 'insect',
}
# panel: (animal, surface, does blood carry the oxygen?)
FACTS = {
    'earthworm': ('earthworm', 'skin', True),
    'planarian': ('planarian', 'skin', False),
    'fish': ('fish', 'gills', True),
    'insect': ('grasshopper', 'air tubes', False),
}
WANTED = {
    'skin_blood': lambda f: f[1:] == ("skin", True),
    'skin_only': lambda f: f[1:] == ("skin", False),
    'gills': lambda f: f[1] == "gills",
    'tubes': lambda f: f[1] == "air tubes",
}


def solve(case='skin_blood', parts=('earthworm', 'planarian', 'fish', 'insect')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='skin_blood', parts=('earthworm', 'planarian', 'fish', 'insect')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which of the three claims about earthworm and planarian hold."""
    _, worm, worm_blood = FACTS["earthworm"]
    _, flat, flat_blood = FACTS["planarian"]
    true = {"A"} if worm == flat == "skin" else set()
    true |= {"B"} if worm_blood and not flat_blood else set()
    true |= {"C"} if worm_blood and flat_blood else set()  # an open system would still be one
    options = {"ก": {"A", "B"}, "ข": {"B", "C"}, "ค": {"A", "C"}, "ง": {"A", "B", "C"}}
    return [mark for mark, claims in options.items() if claims == true]


PARAMS = {"case": 'skin_blood', "parts": ('earthworm', 'planarian', 'fish', 'insect')}
VARIANTS = [{"case": c, "parts": ('fish', 'earthworm', 'insect', 'planarian')} for c in PICTURE if c != 'skin_blood']
ANSWER = solve(**PARAMS)
