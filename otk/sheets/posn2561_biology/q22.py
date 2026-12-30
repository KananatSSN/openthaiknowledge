"""Q22: an inner skeleton is not found only in vertebrates (ก)."""

PICTURE = {
    'inner': 'star',
    'moult': 'beetle',
    'fluid': 'worm',
    'backbone': 'fish',
}
# animal: (what holds it up, has a backbone?)
FACTS = {
    'star': ('plates under the skin', False),
    'beetle': ('hard shell that is shed', False),
    'worm': ('fluid under pressure', False),
    'fish': ('bones inside', True),
}
WANTED = {
    'inner': lambda f: "under" in f[0] and "plates" in f[0],
    'moult': lambda f: "shed" in f[0],
    'fluid': lambda f: "fluid" in f[0],
    'backbone': lambda f: f[1],
}


def solve(case='inner', parts=('star', 'beetle', 'worm', 'fish')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='inner', parts=('star', 'beetle', 'worm', 'fish')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The false claim about skeletons."""
    inner = [backbone for frame, backbone in FACTS.values() if "under the skin" in frame or "inside" in frame]
    claims = {"ก": all(inner), "ข": True, "ค": "shed" in FACTS["beetle"][0], "ง": "fluid" in FACTS["worm"][0]}
    return [mark for mark, true in claims.items() if not true]


PARAMS = {"case": 'inner', "parts": ('star', 'beetle', 'worm', 'fish')}
VARIANTS = [{"case": c, "parts": ('worm', 'star', 'fish', 'beetle')} for c in PICTURE if c != 'inner']
ANSWER = solve(**PARAMS)
