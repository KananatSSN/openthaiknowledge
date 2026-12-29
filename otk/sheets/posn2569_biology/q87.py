"""Q87: the small intestine works with rings of circular and lengthwise muscle, as an earthworm does (ค)."""

PICTURE = {
    'like a worm': 'peristalsis',
    'mixes': 'segmentation',
    'shortens': 'shortening',
    'rest': 'rest',
}
# movement: (circular muscle, lengthwise muscle, food moves on?)
FACTS = {
    'peristalsis': ('one ring, travelling', 'relaxed ahead', True),
    'segmentation': ('many rings, in place', 'relaxed', False),
    'shortening': ('relaxed', 'contracted', False),
    'rest': ('relaxed', 'relaxed', False),
}
WANTED = {
    'like a worm': lambda f: f[2],
    'mixes': lambda f: "many" in f[0],
    'shortens': lambda f: f[1] == "contracted",
    'rest': lambda f: f[:2] == ("relaxed", "relaxed"),
}


def solve(case='like a worm', parts=('peristalsis', 'segmentation', 'shortening', 'rest')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='like a worm', parts=('peristalsis', 'segmentation', 'shortening', 'rest')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'like a worm', "parts": ('peristalsis', 'segmentation', 'shortening', 'rest')}
VARIANTS = [{"case": c, "parts": ('shortening', 'peristalsis', 'rest', 'segmentation')} for c in PICTURE if c != 'like a worm']
ANSWER = solve(**PARAMS)
