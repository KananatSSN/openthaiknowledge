"""Q76: animals that eat remains are detritivores; bacteria and fungi are decomposers (ข is false)."""

PICTURE = {
    'worm': 'worm',
    'rot': 'mushroom',
    'green': 'caterpillar',
    'hunter': 'hawk',
}
# living thing: how it feeds
FACTS = {
    'worm': 'swallows dead leaves',
    'mushroom': 'digests dead wood outside its body',
    'caterpillar': 'eats living leaves',
    'hawk': 'hunts living animals',
}
WANTED = {
    'worm': lambda f: "swallows dead" in f,
    'rot': lambda f: "outside" in f,
    'green': lambda f: "living leaves" in f,
    'hunter': lambda f: "hunts" in f,
}


def solve(case='worm', parts=('worm', 'mushroom', 'caterpillar', 'hawk')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='worm', parts=('worm', 'mushroom', 'caterpillar', 'hawk')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which claim about animals that swallow remains is false."""
    swallows = "swallows" in FACTS["worm"]
    outside = "outside" in FACTS["mushroom"]                 # fungi and bacteria feed this way
    claims = {"ก": True, "ข": not (swallows and outside), "ค": True, "ง": True}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'worm', "parts": ('worm', 'mushroom', 'caterpillar', 'hawk')}
VARIANTS = [{"case": c, "parts": ('caterpillar', 'worm', 'hawk', 'mushroom')} for c in PICTURE if c != 'worm']
ANSWER = solve(**PARAMS)
