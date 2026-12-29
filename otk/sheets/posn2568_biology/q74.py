"""Q74: earthworms use circular and longitudinal muscles in turn (ข)."""

PICTURE = {
    'worm': 'earthworm',
    'feet': 'starfish',
    'jet': 'jellyfish',
    'wing': 'dragonfly',
}
# animal: what drives it
FACTS = {
    'jellyfish': 'bell and water jet',
    'earthworm': 'circular and longitudinal muscles',
    'starfish': 'water vascular system',
    'dragonfly': 'muscles on the wings',
}
WANTED = {
    'worm': lambda f: f.startswith("circular"),
    'feet': lambda f: f.startswith("water"),
    'jet': lambda f: f.startswith("bell"),
    'wing': lambda f: f.startswith("muscles"),
}


def solve(case='worm', parts=('jellyfish', 'earthworm', 'starfish', 'dragonfly')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='worm', parts=('jellyfish', 'earthworm', 'starfish', 'dragonfly')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'worm', "parts": ('jellyfish', 'earthworm', 'starfish', 'dragonfly')}
VARIANTS = [{"case": c, "parts": ('starfish', 'jellyfish', 'dragonfly', 'earthworm')} for c in PICTURE if c != 'worm']
ANSWER = solve(**PARAMS)
